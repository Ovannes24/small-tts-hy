from teacher import *
import random,re,multiprocessing as mp
from pathlib import Path
random.seed(432)
words=re.findall('[ա-և]+',open('words').read().lower().replace('՞',''))
def sentence():
 w=[]
 for i in range(random.randint(5,9)):
  if random.random()<.17:
   w.append(''.join(random.choice('բգդզթժլխծկհձղճմյնշչպջռսվտրցփքֆ')+random.choice(['ա','ի','ո','ու','ե','ը','ա']) for _ in range(random.randint(1,3)))+random.choice(['ն','','մ','ս','']))
  else:w.append(random.choice(words[:random.choice([125,len(words),len(words),len(words)])]))
 return ' '.join(w)+random.choice('........?!')
texts=[sentence() for _ in range(580)]
def make(i):
 text=texts[i]; t=''.join(phonemize_espeak(text,'hy')[0]);a,d,s=run(t);np.savez('data/%04d'%i,a=a,d=d,s=s,text=text)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with mp.Pool(3,initializer=setup) as pool:
  for i,_ in enumerate(pool.imap(make,range(len(texts)))):
   if i%50==0:print(i,flush=True)
