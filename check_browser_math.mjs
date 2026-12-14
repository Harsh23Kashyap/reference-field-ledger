import fs from 'node:fs';import assert from 'node:assert/strict';import {compare} from './site/model.mjs';
const data=JSON.parse(fs.readFileSync('site/data.json'));
for(const row of data.pairs){for(const scenario of Object.keys(data.scenarios)){const out=compare(data,row.a,row.b,scenario);assert.ok(Math.abs(out.min-row.minimum_gap)<1e-9);assert.ok(Math.abs(out.max-row.maximum_gap)<1e-9);assert.ok(Math.abs(out.gap-(data.scenarios[scenario][row.a].score-data.scenarios[scenario][row.b].score))<1e-12);}}
for(const [name,file]of [['source','normalized.json'],['scenarios','scenarios.json'],['pairs','pairs.json'],['summary','summary.json']])assert.deepEqual(data[name],JSON.parse(fs.readFileSync('results/'+file)));
assert.throws(()=>compare(data,'missing','missing'));console.log('Browser comparisons checked946pairs ×20fields; full site projection equals frozen science.');
