// BLACKDIAMOND V19: parse-safe interface for legacy PS4 WebKit.
// This facade deliberately does not pretend a kernel primitive exists.
// The legacy BigInt-dependent experimental implementation is retained separately.
import { hxBridge, hxBridgeStatus } from "./hx_kevent.js";
const U32 = 4294967296;
function word(n) {
  if (typeof n !== "number" || !Number.isFinite(n) || !Number.isInteger(n) || n < 0 || n >= U32)
    throw new RangeError("HX_U32_INVALID");
  return n >>> 0;
}
export function u64(lo, hi) { return Object.freeze({low: word(lo), hi: word(hi)}); }
export function add64(a,b) {
  const x=u64(a.low,a.hi), y=u64(b.low,b.hi), sum=x.low+y.low;
  return u64(sum>>>0,(x.hi+y.hi+(sum>=U32?1:0))>>>0);
}
export function sub64(a,b) {
  const x=u64(a.low,a.hi), y=u64(b.low,b.hi);
  return u64((x.low-y.low)>>>0,(x.hi-y.hi-(x.low<y.low?1:0))>>>0);
}
export function hex64(x) {
  const v=u64(x.low,x.hi);
  return "0x"+v.hi.toString(16).padStart(8,"0")+v.low.toString(16).padStart(8,"0");
}
export function int64FromWords(x) {
  const v=u64(x.low,x.hi);
  const bridge=hxBridge();
  return new bridge.int64(v.low,v.hi);
}
export function userlandRead8(address) {
  const bridge=hxBridge();
  const result=bridge.p.read8(int64FromWords(address));
  if (!result || typeof result.low!=="number" || typeof result.hi!=="number")
    throw new Error("HX_READ8_BAD_RESULT");
  return u64(result.low,result.hi);
}
export function userlandWrite8(address,value) {
  const bridge=hxBridge();
  bridge.p.write8(int64FromWords(address),int64FromWords(value));
}
export function kernelStatus() {
  const status=hxBridgeStatus();
  return Object.freeze({bridgeRegistered:status.available,kernelVerified:false,firmware1404Verified:false,stage3Enabled:false});
}
function unavailable(stage) {
  throw new Error("HX_"+stage+"_UNVERIFIED: kernel chain for 14.04 has not been validated");
}
export function bindPage(page) {
  // Validate caller input without claiming a kernel mapping.
  const v=u64(page.low,page.hi);
  if (v.low===0 && v.hi===0) throw new RangeError("HX_PAGE_ZERO");
  if ((v.low & 0xfff)!==0) throw new RangeError("HX_PAGE_UNALIGNED");
  unavailable("BIND_PAGE");
}
export function stage3(){ unavailable("STAGE3_LAYOUT"); }
export function stage4(){ unavailable("STAGE4_LAYOUT"); }
export function armRootKq(){ unavailable("ROOT_KQUEUE"); }
export function kread8(){ unavailable("KREAD8"); }
export function kwrite8(){ unavailable("KWRITE8"); }
