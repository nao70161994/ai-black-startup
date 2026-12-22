"""Protection against stale writes between tabs and between app versions."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_shared_save_protects_primary_and_all_recovery_data():
    subprocess.run(["node", "-e", r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const window = {};
for (const file of ['storage', 'save']) {
  vm.runInNewContext(fs.readFileSync('js/runtime/' + file + '.js', 'utf8'), { window, console });
}
const key = 'ai_black_startup_save_v1';
const guarded = key + '_guarded';
const runtime = window.AIBS_CREATE_SAVE_RUNTIME({ saveKey: key, schemaVersion: 4 });
const legacy = '{"schemaVersion":1,"companyLevel":4}';
const legacyValues = new Map([[key, legacy], [key + '_backup', '{"schemaVersion":1,"companyLevel":3}'],
  [key + '_checkpoint', '{"schemaVersion":1,"companyLevel":2}'],
  [key + '_slot_1', '{"schemaVersion":1,"companyLevel":1}']]);
let quotaExceeded = false;
const physical = {
  getItem: k => legacyValues.get(k) ?? null,
  setItem: (k, v) => {
    if (quotaExceeded && k === guarded) throw Object.assign(new Error('quota'), { name: 'QuotaExceededError' });
    legacyValues.set(k, String(v));
  },
  removeItem: k => legacyValues.delete(k),
};
let tail = Promise.resolve();
let running = false;
const locks = { request(name, callback) {
  assert.equal(name, guarded);
  const request = tail.then(() => {
    assert.equal(running, false);
    running = true;
    try { return callback(); } finally { running = false; }
  });
  tail = request.catch(() => {});
  return request;
}};
const open = (lockManager = locks) => window.AIBS_CREATE_SAVE_COORDINATOR(
  window.AIBS_CREATE_STORAGE_FACADE(physical), key, lockManager);
const save = (tab, companyLevel) => tab.run(() => runtime.save(tab.storage, { companyLevel }));

(async () => {
  const a = open();
  const b = open();
  const earlier = runtime.load(a.storage);
  assert.equal(earlier.migratedFrom, 1);
  assert.equal(earlier.data.schemaVersion, 4);
  assert.equal(earlier.data.companyLevel, 4);

  quotaExceeded = true;
  await assert.rejects(() => save(b, 7), { name: 'QuotaExceededError' });
  assert.equal(physical.getItem(guarded), null);
  assert.equal(physical.getItem(key), legacy);
  assert.equal(runtime.load(b.storage).data.companyLevel, 4);
  quotaExceeded = false;

  const sameOriginWrites = await Promise.allSettled([save(b, 7), save(a, 4)]);
  assert.equal(sameOriginWrites[0].status, 'fulfilled');
  assert.equal(sameOriginWrites[1].reason.code, 'STALE_SAVE');
  await save(b, 8);
  const protectedRaw = physical.getItem(guarded);
  const protectedValues = JSON.parse(protectedRaw).values;
  assert.equal(JSON.parse(protectedValues[key]).companyLevel, 8);
  assert.equal(JSON.parse(protectedValues[key + '_backup']).companyLevel, 7);
  assert.equal(JSON.parse(protectedValues[key + '_checkpoint']).companyLevel, 2);
  assert.equal(runtime.loadSlot(b.storage, 1).data.companyLevel, 1);

  await assert.rejects(() => save(a, 4), { code: 'STALE_SAVE' });
  await assert.rejects(() => a.run(() => {
    runtime.checkpointCurrent(a.storage);
    a.storage.removeItem(key);
  }), { code: 'STALE_SAVE' });
  assert.equal(physical.getItem(guarded), protectedRaw);

  // Simulate the shipped pre-fix app writing and rotating its legacy keys.
  runtime.save(physical, { companyLevel: 4 });
  runtime.save(physical, { companyLevel: 4 });
  assert.equal(physical.getItem(guarded), protectedRaw);
  const c = open();
  assert.equal(runtime.load(c.storage).data.companyLevel, 8);
  assert.equal(runtime.hasBackup(c.storage), true);

  const noLocks = open(null);
  assert.equal(runtime.load(noLocks.storage).data.companyLevel, 8);
  assert.throws(() => save(noLocks, 9), { code: 'SAVE_LOCK_UNAVAILABLE' });
  quotaExceeded = true;
  await assert.rejects(() => save(c, 9), { name: 'QuotaExceededError' });
  assert.equal(runtime.load(c.storage).data.companyLevel, 8);
  quotaExceeded = false;
  assert.equal(physical.getItem(guarded), protectedRaw);
})().catch(error => { console.error(error); process.exitCode = 1; });
"""], cwd=ROOT, check=True)


def test_app_autosave_cannot_replace_the_later_tabs_save():
    subprocess.run(["node", "-e", r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const key = 'ai_black_startup_save_v1';
const bundle = key + '_guarded';
let now = Date.now();
class Clock extends Date { static now() { return now; } }
const seed = JSON.stringify({ schemaVersion: 1, companyLevel: 4, money: 25000, totalMoney: 25000, lastSavedAt: now });
const disk = new Map([[key, seed]]);
const localStorage = {
  getItem: k => disk.get(k) ?? null,
  setItem: (k, v) => disk.set(k, String(v)),
  removeItem: k => disk.delete(k),
};
let tail = Promise.resolve();
const locks = { request(_, callback) {
  const result = tail.then(callback);
  tail = result.catch(() => {});
  return result;
}};
const files = Array.from(fs.readFileSync('index.html', 'utf8').matchAll(/<script src="([^"?]+)/g), match => match[1]);
const code = files.map(path => fs.readFileSync(path, 'utf8')).join('\n');

function open(lockManager = locks, diskStorage = localStorage) {
  const elements = new Map();
  let autosave;
  function element(id) {
    if (!elements.has(id)) elements.set(id, {
      id, innerHTML: '', textContent: '', hidden: false, className: '',
      classList: { add() {}, remove() {}, toggle() {} },
      addEventListener(name, action) { this[name] = action; },
      closest() { return element(id + '-parent'); },
      querySelectorAll() { return []; },
    });
    return elements.get(id);
  }
  const events = {};
  const document = {
    addEventListener(name, action) { if (name === 'DOMContentLoaded') action(); else events[name] = action; },
    getElementById: element,
  };
  const window = { setTimeout() { return 1; }, clearTimeout() {}, addEventListener() {},
    setInterval(action) { autosave = action; return 1; } };
  vm.runInNewContext(code, { window, document, navigator: { locks: lockManager },
    localStorage: diskStorage, Date: Clock, location: { protocol: 'http:', search: '' }, console: { warn() {}, error: console.error } });
  return { element, get autosave() { return autosave; },
    hide() { document.visibilityState = 'hidden'; events.visibilitychange?.(); } };
}

(async () => {
  const older = open();
  await tail;
  const newer = open();
  await tail;
  await newer.element('saveButton').click();
  const explicitRevision = JSON.parse(disk.get(bundle)).revision;
  now += 75;
  newer.hide();
  await tail;
  assert.equal(JSON.parse(disk.get(bundle)).revision, explicitRevision + 1);
  const protectedRaw = disk.get(bundle);
  const saved = JSON.parse(protectedRaw);
  assert.ok(saved.revision >= 3);
  assert.equal(JSON.parse(saved.values[key]).schemaVersion, 4);
  assert.equal(JSON.parse(saved.values[key]).companyLevel, 4);
  assert.ok(saved.values[key + '_backup']);
  assert.equal(disk.get(key), seed);

  assert.equal(await older.autosave(), false);
  assert.equal(await older.autosave(), false);
  assert.equal(disk.get(bundle), protectedRaw);
  assert.match(older.element('saveManagerStatus').textContent, /別のタブで保存が更新/);
  await older.element('saveButton').click();
  assert.equal(disk.get(bundle), protectedRaw);
  const unsupported = open(null);
  await tail;
  assert.equal(unsupported.element('companyLevel').textContent, 4);
  assert.match(unsupported.element('saveManagerStatus').textContent, /安全に保存できない/);
  assert.equal(disk.get(bundle), protectedRaw);
  const storageDenied = {
    getItem() { throw new Error('storage denied'); },
    setItem() { throw new Error('storage denied'); },
  };
  const temporary = open(null, storageDenied);
  await temporary.element('saveButton').click();
  assert.match(temporary.element('saveManagerStatus').textContent, /一時保存しました.*JSONを書き出し/);
  assert.doesNotMatch(temporary.element('saveManagerStatus').textContent, /ゲームを保存しました/);
  assert.equal(disk.get(bundle), protectedRaw);

  for (const restore of [true, false]) {
    disk.clear();
    const original = '  ' + seed + '\n';
    disk.set(key + '_backup', original);
    const choice = open();
    const stale = open();
    choice.hide();
    await tail;
    assert.equal(choice.autosave, undefined);
    assert.equal(choice.element('chooseRestore').hidden, false);
    assert.equal(disk.has(bundle), false);
    await choice.element(restore ? 'chooseRestore' : 'chooseNew').click();
    await tail;
    assert.equal(choice.element('companyLevel').textContent, restore ? 4 : 1);
    await choice.autosave();
    await choice.autosave();
    const after = disk.get(bundle);
    const values = JSON.parse(after).values;
    assert.equal(JSON.parse(values[key]).companyLevel, restore ? 4 : 1);
    assert.equal(values[key + '_checkpoint'], original);
    assert.equal(disk.get(key + '_backup'), original);
    await stale.element(restore ? 'chooseNew' : 'chooseRestore').click();
    assert.equal(stale.autosave, undefined);
    assert.equal(disk.get(bundle), after);
    assert.equal(open().element('companyLevel').textContent, restore ? 4 : 1);
    await tail;
  }
  disk.clear();
  disk.set(key + '_backup', seed);
  const interrupted = open();
  disk.set(key, seed); // legacy tab saves while the user decides
  await interrupted.element('chooseNew').click();
  assert.equal(interrupted.autosave, undefined);
  assert.equal(disk.has(bundle), false);
  disk.delete(key);
  const noLock = open(null);
  await noLock.element('chooseRestore').click();
  assert.equal(noLock.autosave, undefined);
  assert.equal(disk.has(bundle), false);
  for (const original of ['{bad', '{"schemaVersion":99}']) {
    disk.set(key + '_backup', original);
    const protectedTab = open();
    await tail;
    assert.equal(protectedTab.autosave, undefined);
    assert.equal(disk.get(key + '_backup'), original);
    assert.equal(disk.has(bundle), false);
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
"""], cwd=ROOT, check=True)
