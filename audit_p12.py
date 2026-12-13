#!/usr/bin/env python3
"""Read-only P12 source audit; no console, no exploit execution."""
import argparse, json, re, sys
from pathlib import Path

def audit(folder):
    p=Path(folder)
    jb=(p/'jb-g.js').read_text(encoding='utf-8')
    offsets=(p/'ps4_offsets.js').read_text(encoding='utf-8')
    match=re.search(r'const NEED_K\s*=\s*OWN_KERNEL_STAGE\s*\?\s*\[\]\s*:\s*\[([^]]+)\]',jb,re.S)
    keys=re.findall(r'"(k_[a-zA-Z0-9_]+)"',match.group(1)) if match else []
    fw=re.search(r'PS4\["14\.04"\]\s*=\s*Object\.assign\(\{\},\s*PS4\["14\.00"\],\s*\{(.*?)\n\}\);',offsets,re.S)
    return {'source_dir':str(p),'14_04_table_present':bool(fw),'14_04_explicit_kernel_none':bool(fw and 'kernel=NONE' in fw.group(1)),'host_kernel_required_keys':keys,'host_guard_is_bypassed_for_afterglow':bool(match),'notes':['Host guard NEED_K and afterglow firmware table are different mechanisms.','No values inferred or added. Kernel R/W not verified.']}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('p12_folder');ap.add_argument('--json',action='store_true');a=ap.parse_args()
    r=audit(a.p12_folder);print(json.dumps(r,indent=2,ensure_ascii=False))
    sys.exit(0 if r['14_04_table_present'] and r['host_kernel_required_keys'] else 2)
