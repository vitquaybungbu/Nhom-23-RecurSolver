// INT-07: pure UI contract helpers; no conversion of exact coefficients to JS numbers.
import type { RecurrenceProblem, SequenceInferResult, SolutionResult, SolveMethod } from './types/api';

export const isAsymptoticMethod = (method: SolveMethod) => method === 'MASTER_THEOREM' || method === 'AKRA_BAZZI';
const integer = /^-?\d+$/;
const rational = /^-?\d+(?:\/[1-9]\d*)?$/;

export function makeProblem(recurrence: string, initial: string[], variable: string, start: string, method: SolveMethod): RecurrenceProblem {
  if (!/^[a-z]$/.test(variable)) throw new Error('Biến chỉ số phải là một chữ cái thường.');
  if (!/^\d+$/.test(start) || Number(start) > 1000) throw new Error('Chỉ số đầu phải là số nguyên từ 0 đến 1000.');
  if (initial.some(v => !rational.test(v.trim()) || v.trim().length > 100)) throw new Error('Điều kiện đầu phải là số nguyên hoặc phân số p/q hợp lệ. Bớt các ô không cần dùng.');
  const index_start = Number(start);
  return { recurrence, initial_conditions: Object.fromEntries(initial.map((v,i) => [String(index_start+i), v.trim()])), variable, index_start, method };
}

export function solutionInfo(result: SolutionResult) {
  const asymptotic = isAsymptoticMethod(result.method);
  const meta = result.steps.at(-1)?.meta ?? {};
  const conditions = (result.steps[0]?.meta.conditions ?? '').split('\n').filter(Boolean);
  let exceptions: [string, string][] = [];
  if (meta.exceptions) {
    try {
      const parsed: unknown = JSON.parse(meta.exceptions);
      if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
        exceptions = Object.entries(parsed).filter((entry): entry is [string,string] => /^\d+$/.test(entry[0]) && typeof entry[1] === 'string');
      }
    } catch { /* optional metadata: do not crash on a legacy payload */ }
  }
  return { asymptotic, conditions, exceptions, start: meta.formula_start,
    algebraicRootSum: meta.representation === 'algebraic_root_sum',
    coefficientOnly: result.method === 'GENERATING_FUNCTION' && meta.closed_form === 'false' };
}

export function sequenceTransfer(result: SequenceInferResult) {
  if (result.holdout_passed === false) return {solver:null, compute:null};
  const init = Array.from({length: result.order}, (_,i) => result.initial_conditions[String(i)]);
  if (result.order === 0) return { solver: null, compute: {coefficients: ['0'], initial: ['0']} };
  const valid = result.order <= 100 && result.coefficients.length === result.order && init.every(v => typeof v === 'string' && rational.test(v));
  if (!valid || !result.coefficients.every(v => rational.test(v))) return {solver:null, compute:null};
  // Preserve zero-coefficient lag slots: M1 expects the full original initial window.
  const recurrence = 'a(n)=' + result.coefficients.map((v,i) => `(${v})*a(n-${i+1})`).join('+');
  const solver = result.coefficients.some(v => !/^[-]?0(?:\/[1-9]\d*)?$/.test(v)) && recurrence.length <= 2000 && init.every(v => v.length <= 100)
    ? {recurrence, initial: init} : null;
  const compute = [...result.coefficients, ...init].every(v => integer.test(v) && v.length <= 100)
    ? {coefficients: result.coefficients, initial: init} : null;
  return {solver, compute};
}
