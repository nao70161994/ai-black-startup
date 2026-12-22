"use strict";
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const window = {};
for (const file of ['storage', 'save']) {
  vm.runInNewContext(fs.readFileSync('js/runtime/' + file + '.js', 'utf8'), { window });
}
const key = 'ai_black_startup_save_v1';
const bundle = key + '_guarded';
const runtime = window.AIBS_CREATE_SAVE_RUNTIME({ saveKey: key, schemaVersion: 4 });
const raw = money => JSON.stringify({ schemaVersion: 4, companyLevel: 4, money });
const disk = new Map([[key, raw(25)], [key + '_backup', raw(20)],
  [key + '_checkpoint', raw(15)], [key + '_slot_1', raw(10)], [key + '_corrupt', 'broken']]);
let changeDuringRead = false, reads = 0, unavailable = false;
const physical = {
  getItem(k) {
    if (unavailable) throw Error('denied');
    if (changeDuringRead && k === bundle && ++reads === 2) return 'changed';
    return disk.get(k) ?? null;
  },
  setItem(k,v) { disk.set(k,String(v)); },
  removeItem(k) { disk.delete(k); }
};
let tail = Promise.resolve();
const locks = { request(name, callback) {
  assert.equal(name,bundle);
  const result = tail.then(callback);
  tail = result.catch(() => {});
  return result;
}};
const open = () => window.AIBS_CREATE_SAVE_COORDINATOR(window.AIBS_CREATE_STORAGE_FACADE(physical), key, locks);
(async () => {
  const pending = open();
  runtime.save(physical, { money: 50 }); // old writer before migration
  await assert.rejects(() => pending.run(() => runtime.save(pending.storage, { money: 25 })), /STALE_SAVE/);
  assert.equal(disk.has(bundle),false);
  const candidate = open();
  await candidate.run(() => runtime.save(candidate.storage, { money: 225 }));
  await candidate.run(() => {
    runtime.checkpointCurrent(candidate.storage);
    runtime.saveSlot(candidate.storage, '2', { money: 225 });
    runtime.save(candidate.storage, { money: 300 });
  });
  runtime.save(physical, { money: 125 }); // independent legacy fork
  runtime.saveSlot(physical, '2', { money: 125 });
  const before = JSON.stringify([...disk]);
  const rawExport = await candidate.exportRecoveryArchive();
  const archive = JSON.parse(rawExport);
  assert.equal(archive.guardedRaw, disk.get(bundle));
  assert.equal(archive.legacy[key], disk.get(key));
  assert.equal(JSON.stringify([...disk]), before);
  const guard = JSON.parse(archive.guardedRaw);
  assert.equal(JSON.parse(guard.values[key]).money,300);
  assert.equal(JSON.parse(guard.values[key+'_checkpoint']).money,225);
  assert.equal(JSON.parse(guard.values[key+'_slot_2']).money,225);
  assert.equal(JSON.parse(guard.values[key+'_slot_1']).money,10);
  assert.equal(JSON.parse(archive.legacy[key+'_slot_2']).money,125);
  assert.equal(archive.legacy[key+'_corrupt'],'broken');
  assert.throws(() => runtime.importData(rawExport), /format/);
  const selected = runtime.exportData(JSON.parse(guard.values[key]));
  assert.equal(runtime.importData(selected).money,300);
  assert.equal(JSON.stringify([...disk]), before);
  // An invalid guarded bundle must still be exported verbatim, not replaced.
  disk.set(bundle,'invalid guard bytes');
  const invalid = JSON.parse(await open().exportRecoveryArchive());
  assert.equal(invalid.guardedRaw,'invalid guard bytes');
  assert.equal(disk.get(bundle),'invalid guard bytes');
  changeDuringRead = true; reads = 0;
  await assert.rejects(() => candidate.exportRecoveryArchive(), /SAVE_CHANGED_DURING_EXPORT/);
  changeDuringRead = false; unavailable = true;
  await assert.rejects(() => candidate.exportRecoveryArchive(), /denied/);
  console.log('Recovery archive, old/new forks, stale migration, slot/checkpoint and reject unsafe import: PASS');
})().catch(e => { console.error(e); process.exitCode=1; });
