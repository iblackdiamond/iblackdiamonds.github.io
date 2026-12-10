// BLACKDIAMOND V18: unsigned 64-bit arithmetic for legacy PS4 WebKit.
// No BigInt literals or BigInt runtime dependency.
// This module is arithmetic only; it is NOT a kernel read/write primitive.
(function(root,factory){
  var api=factory();
  if(typeof module==="object" && module.exports) module.exports=api;
  root.BD64=api;
})(typeof globalThis!=="undefined"?globalThis:this,function(){
  "use strict";
  var BASE=4294967296;
  function word(n){
    if(typeof n!=="number"||!isFinite(n)||Math.floor(n)!==n||n<0||n>=BASE)
      throw new RangeError("BD64_INVALID_WORD");
    return n>>>0;
  }
  function u64(lo,hi){return {low:word(lo),hi:word(hi)};}
  function parseHex(s){
    if(typeof s!=="string")throw new TypeError("BD64_HEX_REQUIRED");
    s=s.replace(/^0x/i,"");
    if(!/^[a-f0-9]{1,16}$/i.test(s))throw new RangeError("BD64_HEX_INVALID");
    s=("0000000000000000"+s).slice(-16);
    return u64(parseInt(s.slice(8),16),parseInt(s.slice(0,8),16));
  }
  function hex(a){
    a=u64(a.low,a.hi);
    return "0x"+("00000000"+a.hi.toString(16)).slice(-8)+("00000000"+a.low.toString(16)).slice(-8);
  }
  function add(a,b){
    a=u64(a.low,a.hi);b=u64(b.low,b.hi);
    var lo=a.low+b.low;
    return u64(lo>>>0,(a.hi+b.hi+(lo>=BASE?1:0))>>>0);
  }
  function sub(a,b){
    a=u64(a.low,a.hi);b=u64(b.low,b.hi);
    return u64((a.low-b.low)>>>0,(a.hi-b.hi-(a.low<b.low?1:0))>>>0);
  }
  function fromNumber(n){
    if(typeof n!=="number"||!isFinite(n)||Math.floor(n)!==n||n<0||n>Number.MAX_SAFE_INTEGER)
      throw new RangeError("BD64_UNSAFE_NUMBER");
    return u64(n%BASE,Math.floor(n/BASE));
  }
  function read(dv,off,le){
    if(le===undefined)le=true;
    var a=dv.getUint32(off,le),b=dv.getUint32(off+4,le);
    return le?u64(a,b):u64(b,a);
  }
  function write(dv,off,a,le){
    if(le===undefined)le=true;
    a=u64(a.low,a.hi);
    dv.setUint32(off,le?a.low:a.hi,le);
    dv.setUint32(off+4,le?a.hi:a.low,le);
  }
  return {u64:u64,parseHex:parseHex,hex:hex,add:add,sub:sub,fromNumber:fromNumber,read:read,write:write};
});
