from pathlib import Path
import small_hy as h,base64,json,re,zlib
src=Path('small_hy.py').read_text(encoding='utf-8');raw=zlib.decompress(base64.b85decode(re.search("b85decode\\(b'([^']+)'",src)[1]));d={k:getattr(h,k) for k in 'P V letters digits exc weak mean freq'.split()}
mats=next(line for line in src.splitlines() if line.startswith('A=matrix')).replace(';',',').replace('matrix','mat')
core='const '+','.join(k+'='+json.dumps(v,ensure_ascii=False,separators=(',',':')) for k,v in d.items())+",weights=Int8Array.from(atob('"+base64.b64encode(raw).decode()+"'),c=>c.charCodeAt(0));\n"+Path('engine').read_text(encoding='utf-8').replace('@@MATS@@',mats)
Path('index.html').write_text(Path('template.html').read_text(encoding='utf-8').replace('@@CORE@@',core),encoding='utf-8')
