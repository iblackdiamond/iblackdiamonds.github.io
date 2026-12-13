#!/usr/bin/env python3
"""Offline PS4 14.04 ELF segment mapper and synthetic-symbol verifier. No exploit operations."""
import argparse,zipfile,struct,hashlib,json,re,pathlib,collections
EXPECTED='02a24fef18c4993e0c5f1c5a22ea83114dab2d7fb32e7a0d63fce488d90f3563'
def verify(path):
 with zipfile.ZipFile(path) as z:
  names=z.namelist(); get=lambda n:z.read(next(x for x in names if x.endswith('/'+n)))
  b=get('kernel-14.04.bin'); offsets=json.loads(get('offsets.json')); symbols=json.loads(get('symbols.json'))
 sha=hashlib.sha256(b).hexdigest()
 if b[:6]!=b'\x7fELF\x02\x01' or struct.unpack_from('<H',b,18)[0]!=62:raise ValueError('Not x86-64 ELF64 LE')
 phoff=struct.unpack_from('<Q',b,32)[0]; entsz=struct.unpack_from('<H',b,54)[0]; num=struct.unpack_from('<H',b,56)[0]
 seg=[]
 for i in range(num):
  p=phoff+i*entsz
  if p+56>len(b):raise ValueError('Program header out of bounds')
  typ,flags,off,va,pa,fs,ms,align=struct.unpack_from('<IIQQQQQQ',b,p)
  if typ==1:
   if off+fs>len(b):raise ValueError('Segment out of bounds')
   seg.append(dict(file_offset=hex(off),vaddr=hex(va),filesz=fs,memsz=ms,flags=flags,offset=off,va=va))
 def map_offset(off):
  for s in seg:
   if s['offset']<=off<s['offset']+s['filesz']:return s['va']+off-s['offset'],s
  return None,None
 counts=collections.Counter(); examples={}; corrected=[]; observed=set()
 for e in offsets['offsets']:
  off=int(e['fileOffset'],16); raw=int(e['virtualAddress'],16); va,s=map_offset(off)
  category='unmapped' if va is None else 'correct_64' if raw==va else 'low32_only' if raw==(va&0xffffffff) else 'mismatch'
  counts[category]+=1
  if category not in examples:examples[category]={'file_offset':hex(off),'supplied':hex(raw),'segment_corrected':hex(va) if va is not None else None}
  if va is not None:corrected.append({'fileOffset':hex(off),'virtualAddress':hex(va),'source':'ELF_PT_LOAD_mapping_not_symbol_verification'})
  observed.add(off)
 symcounts=collections.Counter(); symexamples={}; lengths=[]
 for e in symbols['symbols']:
  raw=int(e['virtualAddress'],16); name=e.get('name',''); size=int(e.get('size','0'),16)
  matches=[s for s in seg if s['va']<=((raw|0xffffffff00000000))<s['va']+s['filesz']]
  if not matches:category='outside_load_segments'
  elif re.fullmatch(r'sub_[0-9a-fA-F]+',name):category='synthetic_sub_name'
  else:category='other_name'
  symcounts[category]+=1
  if category not in symexamples:symexamples[category]=e
  lengths.append(size)
 report={'project':'BLACKDIAMOND V63','scope':'offline ELF PT_LOAD mapping and metadata consistency, not authenticated symbol provenance','kernel_sha256':sha,'matches_starter_expected_sha256':sha==EXPECTED,'elf_load_segments':[{k:v for k,v in s.items() if k not in ('offset','va')} for s in seg], 'offset_entries':len(offsets['offsets']),'offset_categories':dict(counts),'offset_examples':examples,'corrected_offset_count':len(corrected),'symbol_entries':len(symbols['symbols']),'symbol_name_categories':dict(symcounts),'symbol_examples':symexamples,'symbol_size_zero_count':sum(x==0 for x in lengths),'symbol_name_verdict':'Synthetic sub_* names are not independently validated function boundaries or real kernel symbols.','kernel_rw_verdict':'UNVERIFIED: ELF/static data and WebKit userland logs cannot prove kernel read/write. Requires independently reviewed runtime evidence.','ps4_log_verdict':'NOT_COLLECTED: no new PS4 V63 hardware log supplied.'}
 return report,corrected
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('starter_zip');p.add_argument('--out',default='bd63_report.json');p.add_argument('--corrected',default='bd63_corrected_offsets.json');a=p.parse_args();r,c=verify(a.starter_zip);pathlib.Path(a.out).write_text(json.dumps(r,indent=2));pathlib.Path(a.corrected).write_text(json.dumps({'warning':'Derived ELF address mapping only; not verified symbols or exploit offsets','entries':c},indent=0));print(json.dumps(r,indent=2))
