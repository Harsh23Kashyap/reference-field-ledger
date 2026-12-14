from pathlib import Path
import json
root=Path(__file__).resolve().parent
body={name:json.loads((root/'results'/file).read_text()) for name,file in [('source','normalized.json'),('scenarios','scenarios.json'),('pairs','pairs.json'),('summary','summary.json')]}
(root/'site/data.json').write_text(json.dumps(body,separators=(',',':'),ensure_ascii=False)+'\n')
print('Site projection built only from frozen result files.')
