import fs from 'node:fs';
import assert from 'node:assert/strict';
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8');
const core=read('./core.js'), offsets=read('./ps4_offsets.js'), bridge=read('./hx_kevent.js'), kernel=read('./sp_hx_krw.js'), legacy=read('./sp_hx_krw_legacy_bigint.js');
const findings=[];
function finding(code, level, evidence){findings.push({code,level,evidence});console.log(`${level}: ${code} — ${evidence}`);}
assert.match(bridge,/export function hxBridgeStatus/);
assert.match(bridge,/kernelVerified:\s*false/);
assert.match(kernel,/function unavailable\(stage\)/);
assert.match(kernel,/export function stage3\(\)\s*\{\s*unavailable/);
assert.match(kernel,/export function kread8\(\)\s*\{\s*unavailable/);
finding('BRIDGE_NOT_EXPLOIT','BLOCKER','hx_kevent.js only registers a supplied provider; does not create one');
finding('KERNEL_DISABLED','BLOCKER','stage3/stage4/kread8/kwrite8 explicitly fail closed');
if (/\b(?:0x[0-9a-f]+n|[0-9]+n)\b/i.test(legacy)) finding('LEGACY_BIGINT','NOTICE','Legacy kernel file uses BigInt literals; do not load in unsupported WebKit');
if (!/registerHxProvider\s*\(/.test(core)) finding('CORE_NOT_REGISTERING_BRIDGE','BLOCKER','core.js does not register a provider with hx_kevent.js');
if (/14\.04/.test(offsets)) finding('OFFSETS_PRESENT','INFO','14.04 label exists; static presence is not runtime verification');
fs.writeFileSync(new URL('./V21_AUDIT_REPORT.json',import.meta.url),JSON.stringify({target:'PS4 14.04',hardwareVerified:false,findings},null,2)+'\n');
console.log('V21: source audit completed; no kernel access claimed.');
