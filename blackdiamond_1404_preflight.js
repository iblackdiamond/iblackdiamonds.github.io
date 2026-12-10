/* BLACKDIAMOND 14.04 — read-only preflight; never invokes an exploit */
(function(){'use strict';
const expected='345f559871cde914b8d95c99f823708e9d86f792dcb8141424b14a09911e4d46';
const log=document.getElementById('log'),button=document.getElementById('start');
function write(t){log.textContent+=t+'\n'}
async function fetchFile(n,binary){let r=await fetch('./'+n+'?bdpreflight='+Date.now(),{cache:'no-store'});if(!r.ok)throw Error('HTTP '+r.status);return binary?r.arrayBuffer():r.text()}
async function check(){button.disabled=true;log.textContent='BLACKDIAMOND 14.04 PREFLIGHT — NO EXPLOIT\n';let blockers=[];
let ua=navigator.userAgent||'';write('Browser: '+ua.slice(0,160));if(!/PlayStation 4/i.test(ua)){write('NOTICE: Not PS4 user agent (PC check permitted)')}
if(/PlayStation 4/i.test(ua)&&!/14\.04/.test(ua)){blockers.push('Firmware not recognized as 14.04');write('FAIL: FW 14.04 not detected')}else write('Firmware marker: '+(/14\.04/.test(ua)?'14.04':'NOT DETECTED'));
for(let [n,mark] of [['core.js','establishPrimitive'],['jb-g.js','finishUI(false)'],['afterglow-g.js','bdVerifyHen1404'],['ps4_offsets.js','PS4["14.04"]']]){try{let s=await fetchFile(n);if(s.includes(mark))write(n+': SOURCE MARKER PRESENT — runtime UNVERIFIED');else{blockers.push(n+' missing '+mark);write(n+': MISSING marker')}}catch(e){blockers.push(n+' '+e.message);write(n+': '+e.message)}}
try{let s=await fetchFile('sp_hx_krw.js');if(s.includes('hxBridge')){try{let h=await fetchFile('hx_kevent.js');if(!/export\s+(?:async\s+)?(?:function|const)\s+hxBridge\b/.test(h)){blockers.push('hxBridge export not established');write('hx_kevent.js: no recognized hxBridge export — UNVERIFIED')}else write('hx_kevent.js: export marker present — runtime UNVERIFIED')}catch(e){blockers.push('hx_kevent.js missing');write('hx_kevent.js: '+e.message)}}}catch(e){write('sp_hx_krw.js: '+e.message)}
try{let bin=await fetchFile('hen1404.bin',true);write('hen1404.bin size='+bin.byteLength);if(!crypto||!crypto.subtle||!crypto.subtle.digest){blockers.push('WebCrypto SHA-256 unavailable');write('SHA256 unavailable')}else{let h=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bin)),x=>('0'+x.toString(16)).slice(-2)).join('');write('SHA256 '+h);if(bin.byteLength!==515328||h!==expected){blockers.push('HEN payload differs from claimed upstream 14.04 build');write('FAIL: HEN payload MISMATCH — DO NOT LOAD')}else write('HEN: upstream byte match only — hardware UNVERIFIED')}}catch(e){blockers.push('HEN missing');write('hen1404.bin: '+e.message)}
blockers.push('14.04 WebKit primitive not hardware-verified');write('WebKit 14.04: UNVERIFIED (prior hardware test failed)');
write('---');write('BLOCKERS: '+blockers.length);blockers.forEach((s,i)=>write((i+1)+'. '+s));write('START: BLOCKED — no kernel exploit attempted');button.textContent='START BLOCKED';
}
button.addEventListener('click',()=>check().catch(e=>write('ERROR '+e.message)));})();