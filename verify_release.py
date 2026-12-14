from pathlib import Path
import hashlib,json,subprocess,tempfile,shutil,sys
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,'acquire.py'],cwd=root,check=True)
for manifest in ['FROZEN.json','WEBSITE_RELEASE.json']:
 for name,digest in json.loads((root/manifest).read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
subprocess.run([sys.executable,'check.py'],cwd=root,check=True)
with tempfile.TemporaryDirectory() as folder:
 folder=Path(folder)
 for name in ['run.py','paper-scorecard.json','paper-label-aliases.json']:shutil.copy(root/name,folder/name)
 shutil.copytree(root/'sources/published',folder/'sources/published')
 subprocess.run([sys.executable,'run.py'],cwd=folder,check=True,stdout=subprocess.DEVNULL)
 for path in (root/'results').glob('*.json'):assert (folder/'results'/path.name).read_bytes()==path.read_bytes(),path.name
subprocess.run(['node','check_browser_math.mjs'],cwd=root,check=True)
print('All five fresh canonical results match; source hashes and browser projections pass.')
