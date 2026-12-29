import json,re,sys
out=[];seen=set()
for f in sys.argv[1:-1]:
  for n,l in enumerate(open(f,encoding='utf8'),1):
    l=l.rstrip('\n')
    if not l: continue
    p=l.split('|'); assert len(p)==18,(f,n,p[0],len(p))
    w=p[0]; assert w not in seen,w; seen.add(w)
    assert re.search(r'\*'+w+r'\*',p[5],re.I),(w,'ex1 must hold the base form')
    assert re.search(r'\*\w+\*',p[6]),(w,'ex2')
    bg,*it=p[9].split(';')
    assert bg in 'sky storm grass sun rose night fire sea room'.split(),bg
    for i in it:
      a=i.split(' '); assert len(a)==5 and a[4] in 'fade sink float shake pop still spin run grow'.split(),(w,i)
    assert re.search('[\u0900-\u097f]',p[14]) and re.search('[\u0900-\u097f]',p[16]),w
    out.append(dict(w=w,pos=p[1],ipa=p[2],say=p[3],m=p[4],ex=[p[5],p[6]],tip=p[7],syn=p[8],pic=p[9],es=p[10:14],hi=p[14:18]))
open(sys.argv[-1],'w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(o,ensure_ascii=False) for o in out)+'\n]\n')
print(len(out))
