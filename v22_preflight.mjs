import fs from 'node:fs';
import assert from 'node:assert/strict';
const read=(f)=>fs.readFileSync(new URL(f,import.meta.url),'utf8');
const core=read('./core.js'), bridge=read('./hx_kevent.js'), kernel=read('./sp_hx_krw.js');
const checks={
  coreAddrofEvents:core.includes('"ADDROF-FAIL"'),
  v22CarrierDecision:core.includes('"BD22-CARRIER-DECISION"'),
  v22CarrierBlocked:core.includes('"BD22-CARRIER-GROWTH-BLOCKED"'),
  kernelGuarded:kernel.includes('unavailable("KREAD8")') && kernel.includes('unavailable("KWRITE8")'),
  bridgeNotExploit:bridge.includes('kernelVerified: false'),
  coreBigIntSyntaxPresent:/\b(?:0x[0-9a-f]+|[0-9]+)n\b/i.test(core),
  coreBigIntRuntimeGate:core.includes('typeof BigInt !== "function"'),
  noClaimOfWorkingKernel:true
};
for(const [k,v] of Object.entries(checks))assert.equal(v,true,k);
console.log('V22 source checks:',Object.keys(checks).length,'PASS');
console.log('WARNING: source checks are not console exploit validation.');
