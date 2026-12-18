from pathlib import Path
from PIL import Image, ImageFont, ImageDraw, ImageOps
import os, subprocess, wave, textwrap, json
os.chdir(Path(__file__).parent)
P=Path
frames=[]
for name in ['553','b51','660']:
    sheet=Image.open('imagens/'+name+'.webp').convert('RGB')
    for y in [0,470]:
        for x in [0,836]:
            frames.append(sheet.crop((x+10,y+6,x+826,y+464)))
out=P('audio')
def label(im,xy,txt,size,color,maxwidth):
    draw=ImageDraw.Draw(im)
    while True:
        f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',size)
        if draw.textlength(txt,font=f)<=maxwidth: break
        size-=1
    draw.text(xy,txt,font=f,fill=color,anchor='lm')
gold='#ffbf47'
paper='#fff6e6'
ink='#082729'
for name,n,lines in [('A',0,['DEMITIDO','AOS 53.','E AGORA?']),('B',11,['8 NEGÓCIOS','DEPOIS','DOS 40'])]:
    im=Image.new('RGB',(1280,720),ink)
    im.paste(ImageOps.fit(frames[n],(670,720)),(610,0))
    for j,line in enumerate(lines):
        label(im,(42,202+134*j),line,126,gold if j==1 else paper,540)
    ImageDraw.Draw(im).rectangle((44,574,215,585),gold)
    im.save('capa-'+name+'.jpg',quality=94)
def stamp(t):
    h,v=divmod(round(t*1000),3600000)
    m,v=divmod(v,60000)
    return f'{h:02}:{m:02}:{v//1000:02},{v%1000:03}'
subs=[]
seq=[]
chap=[]
count=0
t=0
with wave.open('audio/voz.wav','wb') as mix:
    for s,section in enumerate(P('roteiro.md').read_text(encoding='utf-8-sig').strip().split('\n\n')):
        head,*lines=section.splitlines()
        title,num,note=head[2:].split(' | ')
        n=int(num)
        chap.append(f'{int(t)//60:02}:{int(t)%60:02} {title}')
        for j,line in enumerate(lines):
            with wave.open(f'audio/{count}.wav','rb') as a:
                if not count: mix.setparams(a.getparams())
                duration=a.getnframes()/a.getframerate()
                mix.writeframes(a.readframes(a.getnframes()))
            groups=textwrap.wrap(line,66,break_long_words=False)
            total=sum(len(g) for g in groups)
            pos=t
            for g in groups:
                end=pos+duration*len(g)/total
                subs.append(f'{len(subs)+1}\n{stamp(pos)} --> {stamp(end)}\n'+textwrap.fill(g,36)+'\n')
                pos=end
            idx={0:[0,1,0,11,9],1:[9,10,11,9],8:[7,7,7,1],9:[8,1,9,8,9,8,10],14:[10,11,11]}.get(s,[n]*len(lines))[j]
            art=frames[idx]
            if j%2: art=art.crop((67,36,749,420))
            im=ImageOps.fit(art,(1280,720))
            d=ImageDraw.Draw(im,'RGBA')
            d.rectangle((0,0,1280,79),(5,30,31,228))
            d.rectangle((0,76,int(1280*(s+1)/15),79),gold)
            label(im,(45,39),title,35,paper,860)
            label(im,(937,39),'MUDANÇA DE VIDA HOJE',23,gold,306)
            if j==0 or (j==2 and 2<=s<=8):
                d.rectangle((0,465,915,545),(5,30,31,235))
                label(im,(44,506),note,38,gold,840)
            elif 2<=s<=8:
                labeltext=['','Primeiro passo','Exemplo ilustrativo','Cuidado'][min(j,3)]
                d.rectangle((0,475,399,540),(5,30,31,233))
                label(im,(36,508),labeltext,31,paper,335)
            im.save(f'audio/{count}.jpg',quality=93)
            seq.extend([f"file '{count}.jpg'",f'duration {duration:.6f}'])
            count+=1
            t+=duration
seq.append(f"file '{count-1}.jpg'")
P('audio/list.txt').write_text('\n'.join(seq)+'\n')
P('legendas.srt').write_text('\n'.join(subs).rstrip()+'\n',encoding='utf8')
P('capitulos.txt').write_text('\n'.join(chap)+'\n',encoding='utf8')
print(count,len(subs),t,flush=True)
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','audio/list.txt','-i','audio/voz.wav','-i','legendas.srt','-map','0:v','-map','1:a','-map','2:s','-t',str(t),'-vf','fps=12,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','21','-c:a','aac','-b:a','96k','-c:s','mov_text','-metadata:s:s:0','language=por','-disposition:s:0','default','-movflags','+faststart','previa.mp4'],check=True)
p=P('previa.mp4')
streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
assert [x['codec_name'] for x in streams]==['h264','aac','mov_text']
assert all(abs(float(x['duration'])-t)<0.3 for x in streams[:2])
print(p.stat().st_size,[(x['codec_name'],x.get('duration')) for x in streams])
