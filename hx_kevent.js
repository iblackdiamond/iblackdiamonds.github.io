// BLACKDIAMOND V15 — strict adapter for an independently verified PS4 bridge.
// This is an interface implementation, NOT a kernel exploit or privilege bypass.
let provider = null;
const required = ["read8", "read4", "write8", "write4", "write2", "write1"];
function assertProvider(x) {
  if (!x || typeof x !== "object") throw new TypeError("HX_PROVIDER_INVALID");
  if (!Array.isArray(x.P) || x.P.length < 30 || !x.P.every(Number.isFinite)) throw new TypeError("HX_GADGET_TABLE_INVALID");
  if (typeof x.int64 !== "function" || typeof x.ka !== "function") throw new TypeError("HX_ADDRESS_API_MISSING");
  if (!x.p || required.some(k => typeof x.p[k] !== "function")) throw new TypeError("HX_MEMORY_API_MISSING");
  for (const k of ["scn", "allocBuf", "zeroBuf", "log", "fin", "h16"]) {
    if (typeof x[k] !== "function") throw new TypeError("HX_API_MISSING:" + k);
  }
  return x;
}
// Only trusted code holding a working primitive should call this after its own verification.
// Registration checks shape, not hardware correctness or firmware compatibility.
export function registerHxProvider(candidate) {
  if (provider) throw new Error("HX_PROVIDER_ALREADY_REGISTERED");
  // Shape checks do not establish that the primitive is functional.
  // Freeze the interface snapshot to prevent accidental reassignment.
  provider = Object.freeze({ ...assertProvider(candidate), P: Object.freeze(candidate.P.slice()), p: Object.freeze({ ...candidate.p }) });
  return true;
}
export function hxBridge() {
  if (!provider) throw new Error("HX_BRIDGE_NOT_READY: no verified primitive/provider registered");
  return provider;
}
export function hxBridgeStatus() {
  return Object.freeze({available: !!provider, code: provider ? "PROVIDER_REGISTERED_UNVERIFIED" : "HX_BRIDGE_NOT_READY", kernelVerified: false, firmwareVerified: false});
}
