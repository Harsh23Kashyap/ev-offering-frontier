import fs from 'node:fs';
import zlib from 'node:zlib';
import assert from 'node:assert/strict';
import { snapshot } from '../website/engine.mjs';
const source=JSON.parse(fs.readFileSync(new URL('../results/first-results.json',import.meta.url)));
const projected=JSON.parse(zlib.gunzipSync(fs.readFileSync(new URL('../website/study.json.gz',import.meta.url))));
assert.deepEqual(projected,source);
let exports=0;
for(const r of source.conditions)for(let m=0;m<4096;m++){
 const p=snapshot(r,m,'  test note  '),k=m.toString(2).split('1').length-1;
 assert.equal(p.simulated_bev_choice_share,r.table[m]);assert.equal(p.launches,k);assert.equal(p.selected_nameplates.length,k);assert.equal(p.same_budget_minimum,r.budgets[k].minimum);assert.equal(p.same_budget_maximum,r.budgets[k].maximum);assert.equal(p.manual_note,'test note');assert.ok(p.simulated_bev_choice_share>=p.same_budget_minimum-1e-10);assert.ok(p.simulated_bev_choice_share<=p.same_budget_maximum+1e-10);exports++;
}
for(const bad of [-1,4096,1.5,NaN,'12'])assert.throws(()=>snapshot(source.conditions[0],bad));
console.log('All',exports,'subset exports and exact public projection pass.');
