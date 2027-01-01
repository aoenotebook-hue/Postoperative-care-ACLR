"""Makes videos/graft_healing.mp4 from the approved start picture. Needs Pillow, numpy and ffmpeg.
Usage: python3 media-kit/graft_healing.py   (writes graft_healing.mp4 in the current folder)"""
import os
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, heapq, subprocess
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'start','graft_healing.jpg')
im=Image.open(SRC).convert('RGB'); X0,Y0,X1,Y1=480,140,780,560
a=np.asarray(im.crop((X0,Y0,X1,Y1))).astype(float); H,W=a.shape[:2]
# graft outline, in double-size crop coordinates
poly=[(128,75),(165,48),(205,95),(246,160),(290,232),(345,335),(392,440),(440,560),(480,680),(504,782),(450,797),(385,797),(335,782),(300,660),(270,560),(225,460),(165,345),(100,250),(70,190),(85,140)]
pm=Image.new('L',(W,H),0); ImageDraw.Draw(pm).polygon([(x/2,y/2) for x,y in poly],fill=255); P=np.asarray(pm)>0
R,G,B=a[...,0],a[...,1],a[...,2]
q=(R-G)-0.8*(G-B)
def blur(z,r): return np.asarray(Image.fromarray(np.clip(z+100,0,255).astype('uint8')).filter(ImageFilter.MedianFilter(r))).astype(float)-100
Pd=np.asarray(pm.filter(ImageFilter.MaxFilter(7)))>0
Pin=np.asarray(pm.filter(ImageFilter.MinFilter(9)))>0
lo=Pin&(q-np.minimum(blur(q,41),8)>11)&(R>95)
core=(Pd&(R-G>55)&(G-B<22))|(Pin&(R-G>42)&(G-B<24))
g=core.copy()
for _ in range(60):
    n=((np.asarray(Image.fromarray((g*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0)&lo)|g
    if (n==g).all(): break
    g=n
core=g
near=lambda z,r: np.asarray(Image.fromarray((z*255).astype('uint8')).filter(ImageFilter.MaxFilter(r)))>0
tips=near(core,31)&Pin&(q-blur(q,11)>3.5)&(q>2)
core=core|tips
near=lambda z,r: np.asarray(Image.fromarray((z*255).astype('uint8')).filter(ImageFilter.MaxFilter(r)))>0
fill=(near(core,5)&Pin)|(near(core,3)&Pd)
# straighten the tendon, rebuild each fibre line across the vessels, bend it back
pts=np.array([(60,20),(110,112),(165,212),(235,305),(295,425),(343,533),(376,634),(408,758),(425,830)])/2.
seg=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; sv=np.arange(0,seg[-1],.5)
cx=np.interp(sv,seg,pts[:,0]); cy=np.interp(sv,seg,pts[:,1])
k=np.hanning(61); k/=k.sum(); sm=lambda v:np.convolve(np.pad(v,30,mode='reflect',reflect_type='odd'),k,'valid')
cx,cy=sm(cx),sm(cy); tx,ty=np.gradient(cx),np.gradient(cy); L=np.hypot(tx,ty); tx/=L; ty/=L
ov=np.arange(-48,48.5,.5)
def samp(z,x,y):
    x=np.clip(x,0,W-1.001); y=np.clip(y,0,H-1.001); x0=x.astype(int); y0=y.astype(int); fx=x-x0; fy=y-y0
    if z.ndim==3: fx=fx[...,None]; fy=fy[...,None]
    return z[y0,x0]*(1-fx)*(1-fy)+z[y0,x0+1]*fx*(1-fy)+z[y0+1,x0]*(1-fx)*fy+z[y0+1,x0+1]*fx*fy
SX=cx[:,None]+ty[:,None]*ov; SY=cy[:,None]-tx[:,None]*ov
st=samp(a,SX,SY); bad=samp(fill.astype(float),SX,SY)>.02; inP=samp(P.astype(float),SX,SY)>.5
rows=np.arange(len(sv)); reb=st.copy()
for c_ in range(len(ov)):
    good=(~bad[:,c_])&inP[:,c_]
    if good.sum()<20: good=(~bad[:,c_])&(samp(Pd.astype(float),SX,SY)[:,c_]>.5)
    if good.sum()<5: continue
    gi=rows[good]
    for ch in range(3):
        col=np.convolve(np.interp(rows,gi,st[good,c_,ch]),np.ones(7)/7,'same')
        reb[:,c_,ch]=np.where(bad[:,c_],np.interp(rows,gi,np.interp(gi,rows,col)),st[:,c_,ch])
rb=reb.copy()
for d_ in (-2,-1,1,2): rb+=np.roll(reb,d_,1)
reb=np.where(bad[...,None],rb/5,st)
yy,xx=np.mgrid[0:H,0:W]; plain=a.copy()
for y,x in zip(*np.where(fill)):
    n=np.argmin((cx-x)**2+(cy-y)**2); o=(x-cx[n])*ty[n]-(y-cy[n])*tx[n]; b=(o+48)/.5
    if 0<=b<len(ov)-1: b0=int(b); plain[y,x]=reb[n,b0]*(1-b+b0)+reb[n,b0+1]*(b-b0)
soft=np.asarray(Image.fromarray((fill*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)))[...,None]/255
soft=np.where(fill[...,None],np.maximum(soft,.75),0)
plain=a*(1-soft)+plain*soft
# distance along the vessels from each tunnel
def dist(seed):
    d=np.full((H,W),1e9); q=[]
    for y,x in zip(*np.where(seed)): d[y,x]=0; q.append((0.,y,x))
    heapq.heapify(q)
    while q:
        k,y,x=heapq.heappop(q)
        if k>d[y,x]: continue
        for j,i in ((0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)):
            v,u=y+j,x+i
            if 0<=v<H and 0<=u<W:
                n=k+(1.414 if i and j else 1)*(1 if core[v,u] else 6)
                if n<d[v,u]: d[v,u]=n; heapq.heappush(q,(n,v,u))
    return d
top=core&(yy<52)&((xx<75)); bot=core&(yy>385)
mid=(yy<H*.52)
D=np.where(mid,dist(top),dist(bot))
for z in (mid,~mid): D[z]/=np.percentile(D[z&core],99.5)
FPS=24; N=240
def frame(n):
    u=np.clip((n/FPS-1.0)/7.2,0,1); u=u*u*(3-2*u)*.6+u*.4
    A=np.clip((u*1.10-D)/.10,0,1)[...,None]; 
    out=plain*(1-A)+a*A; out=np.where(fill[...,None]|(soft>0),out,a)
    f=im.copy(); f.paste(Image.fromarray(np.clip(out,0,255).astype('uint8')),(X0,Y0)); return f
if __name__=='__main__':
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -an -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart graft_healing.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait()
