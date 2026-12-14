from pathlib import Path
import concurrent.futures,hashlib,json,urllib.request,time
root=Path(__file__).resolve().parent;ledger=json.loads((root/'SOURCE_LEDGER.json').read_text())
def acquire(item):
 name,entry=item
 if 'commit' not in entry:return
 p=root/name
 if p.exists():assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'],name;return
 relative=name.removeprefix('sources/published/').removeprefix('sources/upstream/')
 for attempt in range(3):
  try:
   with urllib.request.urlopen(f'https://raw.githubusercontent.com/tap2k/modelun/{entry["commit"]}/{relative}',timeout=45) as r:body=r.read()
   assert hashlib.sha256(body).hexdigest()==entry['sha256'],name
   p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body);return
  except Exception:
   if attempt==2:raise
   time.sleep(1)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(acquire,ledger['files'].items()))
print('Pinned44-model source/transcript snapshot and later license grant verified.')
