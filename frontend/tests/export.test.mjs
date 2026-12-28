import test from 'node:test';
import assert from 'node:assert/strict';
import {exportSolution, ApiError} from '../src/services/api.ts';

const problem = {recurrence:'a(n)=2*a(n-1)', initial_conditions:{'0':'1'}, variable:'n',index_start:0,method:'AUTO'};

test('download format and exact request are sent to export API', async () => {
  const original = globalThis.fetch;
  try {
    for (const [format,type] of [['pdf','application/pdf'],['json','application/json'],['markdown','text/markdown']]) {
      globalThis.fetch = async (url,options) => {
        assert.equal(url,`/api/recurrence/export?format=${format}`);
        assert.equal(options.method,'POST');
        assert.deepEqual(JSON.parse(options.body),problem);
        return new Response('download',{headers:{'Content-Type':type}});
      };
      const blob = await exportSolution(problem,format);
      assert.equal(blob.type,type);
      assert.equal(await blob.text(),'download');
    }
  } finally { globalThis.fetch = original; }
});

test('failed PDF request cannot be treated as a download', async () => {
  const original = globalThis.fetch;
  try {
    globalThis.fetch = async () => Response.json({status:'error',code:'INTERNAL_ERROR',message:'font missing'},{status:503});
    await assert.rejects(exportSolution(problem,'pdf'), e=>e instanceof ApiError && e.status===503);
  } finally { globalThis.fetch = original; }
});
