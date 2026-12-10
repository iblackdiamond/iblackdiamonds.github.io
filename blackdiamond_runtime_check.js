// BLACKDIAMOND runtime compatibility check. No kernel access or payload loading.
export function checkRuntime(env = globalThis) {
  const view = env.DataView && env.DataView.prototype;
  const checks = {
    bigInt: typeof env.BigInt === "function",
    dataView64: !!view && typeof view.setBigUint64 === "function" && typeof view.getBigUint64 === "function",
    arrayBuffer: typeof env.ArrayBuffer === "function",
    typedArray: typeof env.Uint8Array === "function",
  };
  return Object.freeze({ checks, hxKrWParseCompatible: checks.bigInt && checks.dataView64,
    kernelAccessVerified: false, code: checks.bigInt && checks.dataView64 ? "RUNTIME_CAPABLE_ONLY" : "HX_RUNTIME_UNSUPPORTED" });
}
