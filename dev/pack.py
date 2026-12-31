import numpy as np,base64,zlib
from pathlib import Path
m=np.load('model.npz');a=[];init=[]
for i in range(5):
 w=m['arr_'+str(i)]
 if i in (1,2,4):w=w.T
 scale=round(float(abs(w).max())/126,6)
 a.append(np.clip(np.rint(w/scale),-127,127).astype('b').tobytes())
 init.append('%s=matrix(%s,%s,%s)'%('ABCDZ'[i],*w.shape,scale))
s=base64.b85encode(zlib.compress(b''.join(a),9))
with open('small_hy.py','w',encoding='utf-8') as f:
 f.write(Path('front').read_text(encoding='utf-8'));print('mean =',m['mean'].tolist(),file=f);print('raw=iter(array.array("b",zlib.decompress(base64.b85decode('+repr(s)+'))))',file=f);print('def matrix(n,m,s):return [[next(raw)*s for _ in range(m)] for _ in range(n)]',file=f);print(';'.join(init),file=f);f.write(Path('back').read_text(encoding='utf-8'))
