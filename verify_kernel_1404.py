#!/usr/bin/env python3
"""Read-only BLACKDIAMOND PS4 14.04 kernel dump consistency audit."""
import argparse, hashlib, json
from pathlib import Path

def audit(root):
    root=Path(root)
    kernel=root/"kernel-14.04.bin"
    offsets=root/"offsets.json"
    symbols=root/"symbols.json"
    data=kernel.read_bytes()
    off=json.loads(offsets.read_text(encoding="utf-8"))
    sym=json.loads(symbols.read_text(encoding="utf-8"))
    base=int(off["base"],16)
    checks={}
    checks["ELF64 x86-64 header"]=data[:4]==b"\x7fELF" and data[4]==2 and data[5]==1 and data[18:20]==b"\x3e\x00"
    checks["Dump size matches offsets manifest"]=len(data)==off["size"]
    checks["Dump size matches symbols manifest"]=len(data)==sym["size"]
    checks["Base address agrees"]=off["base"].lower()==sym["base"].lower()
    checks["Offset count agrees"]=len(off["offsets"])==off["count"]
    checks["Symbol count agrees"]=len(sym["symbols"])==sym["count"]
    # Exported virtual addresses have truncated high 32 bits; compare lower 32 bits.
    checks["Offset addresses consistent (low 32-bit)"]=all(
        0<=int(x["fileOffset"],16)<len(data) and
        (int(x["virtualAddress"],16)&0xffffffff)==((base+int(x["fileOffset"],16))&0xffffffff)
        for x in off["offsets"])
    checks["Symbol addresses inside image (low 32-bit)"]=all(
        0 <= ((int(x["virtualAddress"],16)-(base&0xffffffff))&0xffffffff)<len(data)
        for x in sym["symbols"])
    checks["No duplicate file offsets"]=len({int(x["fileOffset"],16) for x in off["offsets"]})==len(off["offsets"])
    checks["No duplicate symbol addresses"]=len({x["virtualAddress"] for x in sym["symbols"]})==len(sym["symbols"])
    checks["apm_clone string absent"]=b"apm_clone" not in data
    checks["dsp_clone string present"]=b"dsp_clone" in data
    checks["mixer_clone string present"]=b"mixer_clone" in data
    digest=hashlib.sha256(data).hexdigest()
    lines=["BLACKDIAMOND 14.04 — OFFLINE KERNEL AUDIT","READ-ONLY: no exploit, no PS4 execution","SHA256 "+digest,
           "Kernel bytes: "+str(len(data)),"Offsets: "+str(len(off["offsets"])),"Symbols: "+str(len(sym["symbols"])),""]
    lines += [("PASS " if ok else "FAIL ")+name for name,ok in checks.items()]
    lines += ["","SUMMARY "+str(sum(checks.values()))+"/"+str(len(checks))+" checks",
              "Kernel patch signatures: NOT VERIFIED (no independent signature manifest supplied)",
              "Kernel R/W: NOT VERIFIED","HEN: NOT VERIFIED",
              "NOTE: exported virtualAddress fields are low-32-bit; full 64-bit addresses must be reconstructed using the base."]
    return "\n".join(lines)+"\n",all(checks.values())
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",default=".",help="directory containing kernel-14.04.bin, offsets.json, symbols.json")
    args=ap.parse_args()
    report,ok=audit(args.root)
    print(report)
    raise SystemExit(0 if ok else 1)
