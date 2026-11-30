import sys
from PIL import Image
f,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=Image.open(f); w,h=im.size; seg=-(-h//n)
for i in range(n):
    c=im.crop((0,i*seg,w,min(h,(i+1)*seg)))
    if w>800: c=c.resize((w//2,c.height//2))
    c.save(f'{out}_{i}.png')
print(w,h)
