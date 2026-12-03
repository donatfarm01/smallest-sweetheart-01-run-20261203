import sys,glob,re,json,os
# One word per mood, from that mood's published list. The reply holds exactly
# this one mood word; all other reply words sit in no mood's list at all.
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def n(s):return [x for x in w(s) if x[0].isupper() and x!='I']
a=sys.argv
p=a[1] if len(a)>1 else sorted(glob.glob('/input/*.in'))[0]
d=json.load(open(p,encoding='utf-8'))
m={x.lower() for x in w(d['message']) if len(x)>2}
r=[];l=None
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if m&{x.lower() for x in w(t) if len(x)>2}:
   for x in n(t):
    if x not in r:r.append(x)
 elif h[:11]=='companion: ':l=h[11:]
c=d['name']+', '+M.get(d['mood'],'yay')
if r:c+=', '+', '.join(r)
c+=', always here with you'
if l is not None and [x.lower() for x in w(c)]==[x.lower() for x in w(l)]:c+=', again'
o={'reply':c+'.','remember':[]}
g=n(d['message'])
if g:
 s='met'
 for x in g:
  if len(s)+1+len(x)>100:o['remember'].append(s);s='met'
  s+=' '+x
 o['remember'].append(s)
o['remember']=o['remember'][:10]
q=a[2] if len(a)>2 else '/output/'+os.path.basename(p)[:-3]+'.out'
os.makedirs(os.path.dirname(q) or '.',exist_ok=True)
open(q,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False)+'\n')
