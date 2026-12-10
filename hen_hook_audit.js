/* BLACKDIAMOND 14.04 — passive HEN hook byte classifier.
 * Does not read kernel memory, patch memory, or claim a jailbreak.
 * Feed bytes only from an independently established, authorized read source.
 */
export const HOOK_SITES = Object.freeze({
  '14.04': Object.freeze([
    {label:'mountpfs_hook1',rva:0x6a3e39,original:[0xe8,0x72,0x38,0xf8,0xff]},
    {label:'mountpfs_hook2',rva:0x6a406a,original:[0xe8,0x41,0x36,0xf8,0xff]}
  ])
});
export function classifyHookBytes(firmware, label, bytes) {
  const site=(HOOK_SITES[firmware]||[]).find(x=>x.label===label);
  if(!site) return {status:'UNSUPPORTED',detail:'No known site for firmware/label'};
  if(!bytes || bytes.length!==5 || !Array.from(bytes).every(x=>Number.isInteger(x)&&x>=0&&x<=255))
    return {status:'UNREADABLE',detail:'Five valid bytes required'};
  const unchanged=site.original.every((x,i)=>x===bytes[i]);
  return {status:unchanged?'UNCHANGED':'CHANGED_UNVERIFIED',
    detail:unchanged?'Original bytes remain':'Different bytes alone do not prove a valid HEN hook',rva:site.rva};
}
