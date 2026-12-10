import assert from "node:assert/strict";
import {registerHxProvider,hxBridgeStatus,hxBridge} from "./hx_kevent.js";
import {u64,add64,sub64,hex64,userlandRead8,userlandWrite8,kernelStatus,bindPage,stage3,stage4,armRootKq,kread8,kwrite8} from "./sp_hx_krw.js";
let checks=0;
function test(label,fn){fn();checks++;console.log("PASS",label);}
test("initially no provider",()=>assert.equal(hxBridgeStatus().available,false));
test("missing bridge fails",()=>assert.throws(()=>userlandRead8(u64(1,0)),/HX_BRIDGE_NOT_READY/));
test("unsigned 64-bit carry",()=>assert.deepEqual(add64(u64(0xffffffff,0),u64(1,0)),u64(0,1)));
test("unsigned 64-bit borrow",()=>assert.deepEqual(sub64(u64(0,1),u64(1,0)),u64(0xffffffff,0)));
test("hex representation",()=>assert.equal(hex64(u64(0x89abcdef,0x12345678)),"0x1234567889abcdef"));
test("reject invalid word",()=>assert.throws(()=>u64(-1,0),/HX_U32_INVALID/));
test("reject invalid provider",()=>assert.throws(()=>registerHxProvider({}),/HX_GADGET_TABLE_INVALID/));
const memory=new Map();
const provider={
 P:Array.from({length:30},(_,i)=>i),int64:function(low,hi){this.low=low;this.hi=hi;},
 ka:n=>n,scn:()=>0,allocBuf:()=>({}),zeroBuf:()=>{},log:()=>{},fin:()=>{},h16:()=>"",
 p:{
  read8:a=>memory.get(`${a.hi}:${a.low}`)||{low:0,hi:0},
  write8:(a,v)=>memory.set(`${a.hi}:${a.low}`,{low:v.low,hi:v.hi}),
  read4:()=>0,write4:()=>{},write2:()=>{},write1:()=>{}
 }
};
test("register provider",()=>assert.equal(registerHxProvider(provider),true));
test("provider status remains unverified",()=>{assert.equal(hxBridgeStatus().kernelVerified,false);assert.equal(kernelStatus().firmware1404Verified,false);});
test("duplicate registration rejected",()=>assert.throws(()=>registerHxProvider(provider),/HX_PROVIDER_ALREADY_REGISTERED/));
test("provider gadget snapshot immutable",()=>{provider.P[0]=999;assert.equal(hxBridge().P[0],0);});
test("userland round-trip preserves 64 bits",()=>{
 const a=u64(0x12345678,0xfedcba98),v=u64(0x87654321,0xabcdef01);
 userlandWrite8(a,v);assert.deepEqual(userlandRead8(a),v);
});
test("zero page rejected",()=>assert.throws(()=>bindPage(u64(0,0)),/HX_PAGE_ZERO/));
test("unaligned page rejected",()=>assert.throws(()=>bindPage(u64(1,1)),/HX_PAGE_UNALIGNED/));
for (const [name,fn] of Object.entries({bindPage:()=>bindPage(u64(0x1000,0)),stage3,stage4,armRootKq,kread8,kwrite8})) {
 test(name+" kernel operations fail closed",()=>assert.throws(fn,/UNVERIFIED/));
}
console.log(`V20: ${checks} checks passed. MOCK provider only; NO PS4 kernel access demonstrated.`);
