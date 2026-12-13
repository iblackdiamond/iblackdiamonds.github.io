#!/usr/bin/env python3
"""BLACKDIAMOND V62 offline source-package audit. Standard library only; no PS4 calls."""
import argparse,hashlib,json,struct,zipfile,collections,datetime,pathlib
EXPECTED_SHA='02a24fef18c4993e0c5f1c5a22ea83114dab2d7fb32e7a0d63fce488d90f3563'
BASE=0xffffffffca688000

def audit(path, full=False):
 out={'tool':'BLACKDIAMOND V62','input':str(path),'scope':'offline ZIP metadata and kernel ELF audit','checks':{},'warnings':[]}
 with zipfile.ZipFile(path) as z:
  names=z.namelist(); out['archive']={'entries':len(names),'crc_bad_member':z.testzip()}
  kn=next((x for x in names if x.endswith('/kernel-14.04.bin') and not x.endswith('.gz')),None)
  if not kn: raise ValueError('kernel-14.04.bin missing')
  b=z.read(kn); sha=hashlib.sha256(b).hexdigest();out['kernel']={'size':len(b),'sha256':sha,'sha256_matches_expected':sha==EXPECTED_SHA}
  out['checks']['elf64_x86_64']=len(b)>64 and b[:4]==b'\x7fELF' and b[4]==2 and b[5]==1 and struct.unpack_from('<H',b,18)[0]==62
  if out['checks']['elf64_x86_64']:
   phoff=struct.unpack_from('<Q',b,32)[0]; phentsize=struct.unpack_from('<H',b,54)[0]; phnum=struct.unpack_from('<H',b,56)[0]
   seg=[]
   for i in range(phnum):
    p=phoff+i*phentsize
    if p+56>len(b):out['warnings'].append('program header outside file');break
    typ,flags,offset,vaddr,_,filesz,memsz,_=struct.unpack_from('<IIQQQQQQ',b,p)
    if typ==1:seg.append({'file_offset':hex(offset),'virtual_address':hex(vaddr),'file_size':filesz,'mem_size':memsz,'flags':flags})
   out['kernel']['load_segments']=seg
  gn=next((x for x in names if x.endswith('/kernel-14.04.bin.gz')),None)
  if gn:
   import gzip
   try: out['checks']['gzip_identical']=gzip.decompress(z.read(gn))==b
   except Exception as e:out['checks']['gzip_identical']=False;out['warnings'].append('gzip error: '+str(e))
  for filename,key,arr in [('offsets.json','offsets','offsets'),('symbols.json','symbols','symbols')]:
   n=next((x for x in names if x.endswith('/'+filename)),None)
   if not n:continue
   obj=json.loads(z.read(n)); entries=obj.get(arr,[]); count=obj.get('count'); result={'declared_count':count,'actual_count':len(entries),'count_matches':count==len(entries)}
   if key=='offsets':
    truncated=0; invalid=0; duplicate=0; seen=set(); mismatches=0
    for e in entries:
     try:
      off=int(e['fileOffset'],16);va=int(e['virtualAddress'],16)
      if off in seen:duplicate+=1
      seen.add(off)
      if off>=len(b) or off<0:invalid+=1
      if va!=(BASE+off)&0xffffffffffffffff:
       mismatches+=1
       if va==((BASE+off)&0xffffffff):truncated+=1
     except (ValueError,KeyError,TypeError):invalid+=1
    result.update({'unique_file_offsets':len(seen),'duplicate_file_offsets':duplicate,'out_of_bounds_or_invalid':invalid,'virtual_address_mismatches':mismatches,'match_low_32_bits_only':truncated})
    if truncated:out['warnings'].append('offsets.json virtualAddress values appear truncated to 32 bits; do not use as 64-bit addresses')
   else:
    result['synthetic_name_sample']=[e.get('name') for e in entries[:5]]
    result['named_count']=obj.get('namedCount')
   out[key]=result
  out['checks']['kernel_sha256_matches_expected']=sha==EXPECTED_SHA
  out['checks']['zip_crc_ok']=out['archive']['crc_bad_member'] is None
  out['conclusion']='Research data only. No kernel read/write, exploit, HEN, or hardware success is inferred.'
 return out

def main():
 p=argparse.ArgumentParser();p.add_argument('starter_zip',type=pathlib.Path);p.add_argument('--output',default='bd62_audit_report.json');args=p.parse_args()
 r=audit(args.starter_zip);pathlib.Path(args.output).write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
