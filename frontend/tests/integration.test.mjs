import test from 'node:test';
import assert from 'node:assert/strict';
import {makeProblem, sequenceTransfer, solutionInfo} from '../src/integration.ts';

test('shifted window and exact rationals', () => {
  assert.deepEqual(makeProblem('b(t)=2*b(t-1)', ['3/7'], 't', '3', 'AUTO'), {recurrence:'b(t)=2*b(t-1)', initial_conditions:{'3':'3/7'}, variable:'t', index_start:3, method:'AUTO'});
});
test('empty initial window for theorem and invalid fields', () => {
  assert.deepEqual(makeProblem('T(n)=2*T(n/2)+n', [], 'n','0','MASTER_THEOREM').initial_conditions, {});
  for (const [v,s,i] of [['nn','0',[]],['n','-1',[]],['n','1001',[]],['n','0',['1/0']],['n','0',['']]]) assert.throws(()=>makeProblem('a(n)=a(n-1)',i,v,s,'AUTO'));
});
test('generation metadata, scope and exceptions', () => {
  const info = solutionInfo({method:'GENERATING_FUNCTION',steps:[{meta:{conditions:'a\nb'}},{meta:{closed_form:'false',formula_start:'3',exceptions:'{"2":"99"}'}}]});
  assert.equal(info.coefficientOnly,true); assert.deepEqual(info.conditions,['a','b']); assert.deepEqual(info.exceptions,[['2','99']]); assert.equal(info.start,'3');
  assert.equal(solutionInfo({method:'AKRA_BAZZI',steps:[]}).asymptotic,true);
  assert.deepEqual(solutionInfo({method:'AUTO',steps:[{meta:{exceptions:'bad'}}]}).exceptions,[]);
});
test('transfer exact integers and preserve zero lag', () => {
  const data = sequenceTransfer({order:2, coefficients:['9007199254740993','0'], initial_conditions:{'0':'1','1':'2'}});
  assert.deepEqual(data.compute,{coefficients:['9007199254740993','0'],initial:['1','2']});
  assert.equal(data.solver.recurrence,'a(n)=(9007199254740993)*a(n-1)+(0)*a(n-2)');
});
test('modulo rejects fraction but solver accepts it; zero sequence goes to M6 only', () => {
  const data = sequenceTransfer({order:1,coefficients:['1/2'],initial_conditions:{'0':'3/7'}});
  assert.equal(data.compute,null); assert.deepEqual(data.solver.initial,['3/7']);
  assert.deepEqual(sequenceTransfer({order:0,coefficients:[],initial_conditions:{}}),{solver:null,compute:{coefficients:['0'],initial:['0']}});
});

test('failed holdout blocks transfer to both tools', () => {
  assert.deepEqual(sequenceTransfer({order:1, coefficients:['2'], initial_conditions:{'0':'1'}, holdout_passed:false}), {solver:null,compute:null});
  assert.deepEqual(sequenceTransfer({order:0, coefficients:[], initial_conditions:{}, holdout_passed:false}), {solver:null,compute:null});
});

test('root-sum metadata is distinct from coefficient extraction', () => {
  const info = solutionInfo({method:'CHARACTERISTIC_EQUATION',steps:[{meta:{representation:'algebraic_root_sum',formula_start:'3'}}]});
  assert.equal(info.algebraicRootSum,true); assert.equal(info.coefficientOnly,false); assert.equal(info.start,'3');
  assert.equal(solutionInfo({method:'AUTO',steps:[]}).algebraicRootSum,false);
});
