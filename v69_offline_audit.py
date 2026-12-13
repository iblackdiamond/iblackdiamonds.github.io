#!/usr/bin/env python3
"""Read-only ZIP inspection. Does not execute JavaScript or exploit code."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()

def analyze(starter, probe):
    result={"scope":"offline static evidence only; no PS4/kernel execution",
            "inputs":{},"checks":[],"limitations":[]}
    with zipfile.ZipFile(starter) as z:
        names=z.namelist()
        target="extracted-14.04.bin/kernel-14.04.bin"
        if target not in names: raise ValueError("Kernel dump not found")
        b=z.read(target)
        elf=(b[:4]==b"\x7fELF" and b[4]==2 and b[5]==1)
        result["inputs"]["starter"]={"entries":len(names),"kernel_size":len(b),"kernel_sha256":sha(b),"elf64_little_endian":elf}
        result["checks"].append({"name":"kernel ELF64 little-endian","pass":elf})
    with zipfile.ZipFile(probe) as z:
        names=z.namelist()
        js=z.read("jb-g.js").decode("utf-8",errors="replace")
        offsets=z.read("ps4_offsets.js").decode("utf-8",errors="replace")
        readme=z.read("README-TESTERS.txt").decode("utf-8",errors="replace")
        result["inputs"]["p13"]={"entries":len(names),"jb_sha256":sha(z.read("jb-g.js")),"offsets_sha256":sha(z.read("ps4_offsets.js"))}
        patterns={
            "route controlled by afterglow query":r'OWN_KERNEL_STAGE\s*=\s*!!params\.get\("afterglow"\)',
            "probe implementation referenced":r'probeAfterglow',
            "legacy kernel proof exists":r'kernel-table-present',
            "handoff log marker exists":r'AG-HANDOFF',
            "failure log marker exists":r'AG-FAIL',
            "14.04 firmware entry exists":r'PS4\["14\.04"\]\s*=',
            "14.04 kernel explicitly disabled":r'kernel=NONE'
        }
        for name,pat in patterns.items():
            src=offsets if "firmware" in name or "disabled" in name else js
            result["checks"].append({"name":name,"pass":bool(re.search(pat,src))})
        result["notes"]=["P13 README describes device probing as read-only; this script does not independently establish its runtime safety.",
                         "Presence of routes/markers does not demonstrate that any stage was reached on PS4.",
                         "Kernel dump authenticity and function offsets are not established by this inspection."]
    result["limitations"]=["No console access","No kernel read/write test","No verified exploit","No offsets synthesized"]
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("starter",type=Path);p.add_argument("p13",type=Path)
    p.add_argument("-o","--output",type=Path,default=Path("v69_report.json"))
    a=p.parse_args()
    r=analyze(a.starter,a.p13)
    a.output.write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding="utf-8")
    print("Checks:",sum(x["pass"] for x in r["checks"]),"/",len(r["checks"]))
    print("Report:",a.output)
if __name__=="__main__": main()
