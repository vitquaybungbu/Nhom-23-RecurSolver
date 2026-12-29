// Phan chieu cua backend/app/schemas (phien ban 1). Giu dong bo bang tay.
// Quy uoc: so lon va so huu ty la CHUOI ("p/q"), khong dung `number`.

export type Rational = string;
export type BigIntString = string;

export type RecurrenceType =
  | "LINEAR_HOMOGENEOUS" | "LINEAR_NON_HOMOGENEOUS"
  | "DIVIDE_AND_CONQUER" | "AKRA_BAZZI" | "UNSUPPORTED";

export type SolveMethod =
  | "AUTO" | "CHARACTERISTIC_EQUATION" | "UNDETERMINED_COEFFICIENTS"
  | "GENERATING_FUNCTION" | "MASTER_THEOREM" | "AKRA_BAZZI";

export type StepKind =
  | "SETUP" | "TRANSFORM" | "ROOTS" | "SOLVE_SYSTEM" | "RESULT" | "CHECK";

export type VerificationStatus = "not_verified" | "passed" | "failed" | "unavailable";

export type ErrorCode =
  | "SYNTAX_ERROR" | "MISSING_INITIAL_CONDITIONS" | "INVALID_INPUT"
  | "UNSUPPORTED_RECURRENCE" | "MASTER_NOT_APPLICABLE" | "COMPUTATION_LIMIT"
  | "LEAN_ERROR" | "INTERNAL_ERROR";

export type ComputeMethod = "AUTO" | "ITERATIVE" | "MATRIX_POWER" | "FIDUCCIA";

export interface RecurrenceProblem {
  recurrence: string;
  initial_conditions: Record<string, Rational>;
  variable: string;
  index_start: number;
  method: SolveMethod;
}

export interface SolutionStep {
  index: number;
  kind: StepKind;
  title: string;
  latex: string;
  explanation: string;
  meta: Record<string, string>;
}

export interface NumericCheck {
  status: VerificationStatus;
  terms_checked: number;
  first_mismatch_index: number | null;
}

export interface LeanCheck {
  status: VerificationStatus;
  has_sorry: boolean | null;
  lean_file: string | null;
  log: string | null;
}

export interface VerificationResult {
  numeric: NumericCheck;
  lean: LeanCheck;
}

export interface SolutionResult {
  status: "success" | "error";
  recurrence_type: RecurrenceType;
  method: SolveMethod;
  formula: string;
  formula_latex: string;
  steps: SolutionStep[];
  verification: VerificationResult;
}

export interface ErrorResponse {
  status: "error";
  code: ErrorCode;
  message: string;
  position: number | null;
  details: Record<string, string>;
}

export interface SequenceInferRequest { terms: Rational[]; training_terms?: number; }

export interface SequenceInferResult {
  order: number;
  coefficients: Rational[];
  recurrence: string;
  initial_conditions: Record<string, Rational>;
  terms_given: number;
  uniquely_determined: boolean;
  terms_held_out_checked: number;
  training_terms?: number | null;
  holdout_passed?: boolean | null;
  first_holdout_mismatch?: number | null;
}

export interface ComputeRequest {
  coefficients: BigIntString[];
  initial_values: BigIntString[];
  n: BigIntString;
  modulus: BigIntString;
  method: ComputeMethod;
}

export interface ComputeResult {
  value: BigIntString;
  n: BigIntString;
  modulus: BigIntString;
  method: ComputeMethod;
  elapsed_ms: number | null;
}

// Quy tac Lean: chi coi la "verified" khi PASSED va has_sorry === false.
export const isLeanVerified = (v: VerificationResult): boolean =>
  v.lean.status === "passed" && v.lean.has_sorry === false;
