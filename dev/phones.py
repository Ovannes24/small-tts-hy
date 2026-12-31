V='aeiouE'
P=' '+V+'IpbtdkgPTKfvszxhmnlrRjSZGcwDCWQ'
# c ts, w ts', D dz, C tS, W tS', Q dZ. I: second half of /ai/.
# Merge aspiration & affricates for the time and acoustic models.
def phones(s,d):
 c=[];mid=[];stress=[];ls=0
 for j,x in enumerate(s):
  if x=='_':continue
  if x in 'ˈˌ':ls=1 if x=='ˈ' else .45;continue
  if x in '.?!':continue
  u={'ə':'E','ɪ':'I','ɹ':'r','r':'R','ɡ':'g','ʃ':'S','ʒ':'Z','χ':'x','ʀ':'G','^':' ','$':' '}.get(x,x)
  m=(d[:j].sum()+d[j]/2)
  if c:
   merge={'tʰ':'T','pʰ':'P','kʰ':'K','ts':'c','dz':'D','tS':'C','dZ':'Q','Cʰ':'W','cʰ':'w'}.get(c[-1]+u)
   if merge:c[-1]=merge;mid[-1]=(mid[-1]+m)*.5;continue
  assert u in P,u
  if ls and u in V:m-=1.7
  if x=='^':m+=4
  if x=='$':m-=7
  c.append(u);mid.append(m);stress.append(ls);ls=0
 return ''.join(c),mid,stress
