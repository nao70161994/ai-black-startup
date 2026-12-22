"use strict";

window.AIBS_CREATE_STORAGE_FACADE = function (storage) {
  const memory = {};
  let persistent = Boolean(storage);

  function getItem(key) {
    const normalizedKey = String(key);
    if (persistent) {
      try {
        const value = storage.getItem(normalizedKey);
        if (value !== null) memory[normalizedKey] = String(value);
        return value;
      } catch (error) { persistent = false; }
    }
    return Object.prototype.hasOwnProperty.call(memory, normalizedKey) ? memory[normalizedKey] : null;
  }

  function setItem(key, value) {
    const normalizedKey = String(key);
    const normalizedValue = String(value);
    memory[normalizedKey] = normalizedValue;
    if (persistent) {
      try { storage.setItem(normalizedKey, normalizedValue); }
      catch (error) { persistent = false; }
    }
  }

  function setGuardedItem(key, value) {
    // A failed bundle write must not appear committed, or replace a
    // persistent save with a memory-only shadow.
    if (!persistent) return setItem(key, value);
    storage.setItem(key, value);
    memory[key] = value;
  }

  function removeItem(key) {
    const normalizedKey = String(key);
    delete memory[normalizedKey];
    if (persistent) {
      try { storage.removeItem(normalizedKey); }
      catch (error) { persistent = false; }
    }
  }

  return {
    getItem: getItem,
    setItem: setItem,
    setGuardedItem: setGuardedItem,
    readPersistentItem: function (key) {
      if (!persistent) throw new Error("Persistent storage is unavailable");
      return storage.getItem(String(key));
    },
    removeItem: removeItem,
    isPersistent: function () { return persistent; }
  };
};

// The old app only knows the legacy keys. Once migrated, its running tabs
// cannot replace the new primary, backup, checkpoint, or slots.
window.AIBS_CREATE_SAVE_COORDINATOR = function (storage, saveKey, locks) {
  const bundleKey = saveKey + "_guarded";
  const keys = [saveKey, saveKey + "_backup", saveKey + "_checkpoint", saveKey + "_corrupt",
    saveKey + "_slot_1", saveKey + "_slot_2", saveKey + "_slot_3"];

  function readSnapshot() {
    const raw = storage.getItem(bundleKey);
    const values = {};
    if (raw === null) {
      keys.forEach(function (key) { values[key] = storage.getItem(key); });
      return { raw, values, revision: 0 };
    }
    try {
      const bundle = JSON.parse(raw);
      if (!bundle || bundle.version !== 1 || !Number.isSafeInteger(bundle.revision) || bundle.revision < 1 ||
          !bundle.values || !keys.every(function (key) {
            return bundle.values[key] === null || typeof bundle.values[key] === "string";
          })) throw new Error("Invalid save bundle.");
      keys.forEach(function (key) { values[key] = bundle.values[key]; });
      return { raw, values, revision: bundle.revision };
    } catch (_) {
      return { raw, values, damaged: true };
    }
  }

  function saveError(code) {
    const error = new Error(code);
    error.code = code;
    return error;
  }

  let loaded = readSnapshot();
  let working = null;
  let corruptCopy = null;
  function getItem(key) {
    if (!keys.includes(key)) return storage.getItem(key);
    return (working || loaded.values)[key] ?? null;
  }
  function setItem(key, value) {
    if (!keys.includes(key)) return storage.setItem(key, value);
    if (working) {
      working[key] = String(value);
      return;
    }
    // Loading a corrupt primary can request an archival copy. Stage it until
    // a guarded write succeeds; the original is otherwise still in storage.
    if (key === saveKey + "_corrupt") {
      corruptCopy = String(value);
      return;
    }
    throw saveError("SAVE_NOT_LOCKED");
  }
  function removeItem(key) {
    if (!keys.includes(key)) return storage.removeItem(key);
    if (!working) throw saveError("SAVE_NOT_LOCKED");
    working[key] = null;
  }

  function run(action) {
    function write() {
      const current = readSnapshot();
      if (loaded.damaged || current.damaged) throw saveError("DAMAGED_SAVE_BUNDLE");
      // The bundle is a single localStorage value, compared and replaced under
      // one Web Lock. In migration, compare the actual legacy values loaded.
      if (current.raw !== loaded.raw || (current.raw === null && keys.some(function (key) {
        return current.values[key] !== loaded.values[key];
      }))) throw saveError("STALE_SAVE");
      working = { ...current.values };
      if (corruptCopy !== null) working[saveKey + "_corrupt"] = corruptCopy;
      try {
        const result = action();
        const changed = keys.some(function (key) { return working[key] !== current.values[key]; });
        if (changed) {
          const revision = current.revision + 1;
          const raw = JSON.stringify({ version: 1, revision, values: working });
          storage.setGuardedItem(bundleKey, raw);
          loaded = { raw, values: working, revision };
          corruptCopy = null;
        }
        return result;
      } finally {
        working = null;
      }
    }

    // No concurrent writer exists when the storage facade is memory-only.
    if (!storage.isPersistent()) return write();
    if (!locks || typeof locks.request !== "function") throw saveError("SAVE_LOCK_UNAVAILABLE");
    return locks.request(bundleKey, write);
  }

  // Export both branches as raw records without loading or overwriting either.
  // This is an archive, not an ordinary game-save import. Reject an unstable
  // capture rather than claim it is a consistent snapshot of a racing old tab.
  function exportRecoveryArchive() {
    const capture = function () {
      const legacy = {};
      const guardedRaw = storage.readPersistentItem(bundleKey);
      keys.forEach(function (key) { legacy[key] = storage.readPersistentItem(key); });
      if (guardedRaw !== storage.readPersistentItem(bundleKey) || keys.some(function (key) {
        return legacy[key] !== storage.readPersistentItem(key);
      })) throw saveError("SAVE_CHANGED_DURING_EXPORT");
      return JSON.stringify({ format: "ai-black-startup-recovery-archive", version: 1,
        exportedAt: Date.now(), guardedRaw, legacy }, null, 2);
    };
    return locks && typeof locks.request === "function" ? locks.request(bundleKey, capture) : capture();
  }

  return {
    exportRecoveryArchive,
    storage: { getItem, setItem, removeItem, isPersistent: storage.isPersistent },
    run,
    get damagedRaw() { return loaded.damaged ? loaded.raw : null; }
  };
};
