from PIL import Image
import sys,os
o,w,n,*f=sys.argv[1:];w=int(w);n=int(n)
im=[Image.open(x).convert('RGBA') for x in f];im=[i.resize((w,i.height*w//i.width)) for i in im];H=max(i.height for i in im)
S=Image.new('RGBA',(w*n,H*(-(-len(im)//n))),'#7788aa')
for k,i in enumerate(im):S.paste(i,(k%n*w,k//n*H),i)
S.convert('RGB').save(o)
