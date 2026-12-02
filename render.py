from PIL import Image, ImageDraw, ImageFont
import math, subprocess, random
from pathlib import Path

ROOT=Path(__file__).parent
W,H=1080,1350
def font(n,kind='sans'):
    names={'sans':'DejaVuSans.ttf','bold':'DejaVuSans-Bold.ttf','mono':'DejaVuSansMono.ttf','serif':'DejaVuSerif.ttf'}
    
    for directory in [Path(__file__).parent/'fonts', Path('/usr/share/fonts/truetype/dejavu')]:
        candidate=directory/names[kind]
        if candidate.exists(): return ImageFont.truetype(str(candidate),n)
    raise FileNotFoundError('Install DejaVu fonts or place them in fonts/')
def center(d,s,y,f,fill):
    d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=fill)
def ease(x):
    x=max(0,min(1,x)); return x*x*(3-2*x)
random.seed(2027)
particles=[(random.randrange(65,1015),random.randrange(60,1290),random.uniform(1.5,4),random.random()*6.28) for _ in range(44)]
base=Image.new('RGB',(W,H)); px=base.load()
for y in range(H):
    for x in range(W):
        v=int(250-10*math.hypot((x-430)/1080,(y-460)/1350))
        px[x,y]=(v,v,v)
def card(t):
    im=base.copy(); d=ImageDraw.Draw(im)
    d.rectangle((46,46,1034,1304),outline='#bfc1c4',width=2)
    d.rectangle((58,58,1022,1292),outline='#e0e1e2',width=1)
    for x,y,r,p in particles:
        yy=y+7*math.sin(t*.7+p); v=int(188+35*math.sin(t+p))
        d.ellipse((x-r,yy-r,x+r,yy+r),fill=(v,v,v))
    center(d,'A NEW CHAPTER BEGINS',218,font(23),'#777b80')
    center(d,'2027',310,font(205,'serif'),'#51565c')
    d.line((420,580,660,580),fill='#a4a7ab',width=2)
    center(d,'HAPPY',640,font(59),'#686d73')
    center(d,'NEW YEAR',718,font(85,'serif'),'#454a50')
    center(d,'May the year ahead bring peace,',892,font(30),'#70757a')
    center(d,'new opportunities and meaningful progress.',942,font(30),'#70757a')
    center(d,'Raquel Cruz',1150,font(33,'serif'),'#5b6066')
    return im
code='''year = 2027
wishes = [
    "peace",
    "new opportunities",
    "meaningful progress"
]

print(f"Happy New Year {year}!")'''
def editor(t):
    im=base.copy(); d=ImageDraw.Draw(im)
    center(d,'WRITING THE NEXT CHAPTER',190,font(25),'#777b80')
    d.rounded_rectangle((70,330,1010,1030),radius=24,fill='#ffffff',outline='#c9ccd0',width=2)
    d.rounded_rectangle((70,330,1010,410),radius=24,fill='#eceeef')
    d.rectangle((71,385,1009,410),fill='#eceeef')
    for i,c in enumerate(['#a3a6aa','#babdc1','#d1d3d6']):
        d.ellipse((100+30*i,361,114+30*i,375),fill=c)
    d.text((230,353),'new_chapter.py',font=font(24,'mono'),fill='#71767c')
    n=int(len(code)*ease((t-.5)/5.5)); shown=code[:n]
    for i,line in enumerate(shown.split('\n')):
        y=460+i*49
        d.text((105,y),str(i+1).rjust(2),font=font(25,'mono'),fill='#bdc0c4')
        d.text((170,y),line,font=font(29,'mono'),fill='#4b5159')
    if int(t*2)%2==0 and n<len(code):
        lines=shown.split('\n'); x=170+d.textlength(lines[-1],font=font(29,'mono'))
        y=460+(len(lines)-1)*49; d.rectangle((x+3,y+3,x+5,y+33),fill='#747a82')
    if t>6:
        d.text((170,927),'>>> Happy New Year 2027!',font=font(29,'mono'),fill='#6d737b')
    center(d,'Every new beginning starts with possibility.',1120,font(29),'#777b80')
    return im

def flute(angle):
    layer=Image.new('RGBA',(180,280)); d=ImageDraw.Draw(layer)
    d.polygon([(57,30),(123,30),(115,111),(105,131),(90,140),(75,131),(65,111)],fill=(228,230,232,180))
    d.polygon([(64,76),(116,76),(110,110),(101,126),(90,132),(79,126),(70,110)],fill=(226,176,48,235))
    d.line([(57,30),(65,111),(75,131),(90,140),(105,131),(115,111),(123,30)],fill=(87,95,105,255),width=4)
    d.line((57,30,123,30),fill=(110,118,128,255),width=3)
    d.line((90,140,90,225),fill=(87,95,105,255),width=4)
    d.ellipse((56,219,124,231),outline=(87,95,105,255),width=3)
    for x,y in [(82,92),(98,111),(91,80),(79,117)]:d.ellipse((x-2,y-2,x+2,y+2),fill=(250,250,250,255))
    return layer.rotate(angle,resample=Image.Resampling.BICUBIC)

def celebration(t):
    im=card(t).convert('RGBA'); im.paste(base.crop((340,1135,740,1200)),(340,1135)); fx=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(fx)
    # Staggered silver firework bursts around the main greeting.
    bursts=[(230,220,0.0),(850,260,.7),(155,650,1.6),(920,690,2.3),(520,150,3.1),(190,420,4.0),(870,440,4.7)]
    for cx,cy,start in bursts:
        age=(t-start)%5.8
        if age>2.2:continue
        p=age/2.2; radius=18+145*(1-(1-p)**2)
        alpha=int(230*(1-p)**.7)
        for j in range(20):
            a=j*math.tau/20+start
            r0=radius*(.65+.15*p)
            end=(cx+math.cos(a)*radius,cy+math.sin(a)*radius+28*p*p)
            begin=(cx+math.cos(a)*r0,cy+math.sin(a)*r0+28*p*p)
            d.line([begin,end],fill=([(232,65,99),(60,145,230),(160,78,220),(235,170,25),(38,176,140)][int(start*3)%5]+(alpha,)),width=3)
            x,y=end;d.ellipse((x-3,y-3,x+3,y+3),fill=([(232,65,99),(60,145,230),(160,78,220),(235,170,25),(38,176,140)][int(start*3)%5]+(alpha,)))
    im=Image.alpha_composite(im,fx)
    # Two flutes meet, then gently separate and repeat the toast.
    clink=(.5-.5*math.cos(t*math.pi/2.2))
    left=flute(-12-9*clink);right=flute(12+9*clink)
    im.alpha_composite(left,(int(359+38*clink),1000))
    im.alpha_composite(right,(int(541-38*clink),1000))
    # Keep signature below the animated glasses.
    d=ImageDraw.Draw(im)
    center(d,'Raquel Cruz',1240,font(27,'serif'),'#5b6066')
    if clink>.9:
        for a in [-2.4,-1.6,-.8]:
            x,y=540,1025
            d.line((x+math.cos(a)*18,y+math.sin(a)*18,x+math.cos(a)*35,y+math.sin(a)*35),fill='#818994',width=3)
    return im.convert('RGB')


SOURCE = Path(__file__).read_text().split('SOURCE =')[0].splitlines()
def source_frame(t):
    im=base.copy();d=ImageDraw.Draw(im)
    center(d,'THE CODE BEHIND THE CELEBRATION',55,font(26),'#555b63')
    d.rounded_rectangle((35,115,1045,1260),radius=20,fill='white',outline='#c9ccd0',width=2)
    start=int(max(0,t-1)/18*max(0,len(SOURCE)-39))
    for j,line in enumerate(SOURCE[start:start+39]):
        d.text((52,140+j*28),f'{start+j+1:03}  '+line,font=font(13,'mono'),fill='#4b5159')
    return im
fps=24; duration=30
if __name__ == '__main__':
    proc=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(ROOT/'Happy_New_Year_2027_Final.mp4')],stdin=subprocess.PIPE,stderr=open(ROOT/'final.log','w'))
    for i in range(fps*duration):
        t=i/fps
        if t<20: im=source_frame(t)
        elif t<21: im=Image.blend(source_frame(20),celebration(0),ease(t-20))
        else: im=celebration(t-21)
        proc.stdin.write(im.tobytes())
    proc.stdin.close();assert proc.wait()==0
    celebration(1.2).save(ROOT/'final_preview.jpg')
