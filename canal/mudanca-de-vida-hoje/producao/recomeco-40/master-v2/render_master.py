#!/usr/bin/env python3
"""Reprodução do piloto EP001; usa narração autorizada e seus tempos reais.
Licença: jamais publicar a voz HeyGen Free. Substituir por WAV comercialmente autorizado e alinhamento por caracteres antes de RENDER_PUBLICAVEL.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import argparse, json, re, textwrap, math, subprocess, wave, shutil, concurrent.futures, os
import numpy as np

ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
FPS=24
FONTS=Path('/usr/share/fonts/truetype/artifacts')
def font(n=42,b=True):
    paths=[FONTS/'lato'/('Lato_700Bold.ttf' if b else 'Lato_400Regular.ttf'),Path('C:/Windows/Fonts/arialbd.ttf' if b else 'C:/Windows/Fonts/arial.ttf')]
    return ImageFont.truetype(str(next(p for p in paths if p.exists())),n)
def run(args):
    subprocess.run(args,check=True)
def stamp(s):
    m=round(s*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
def load_sections():
    return [(s.splitlines()[0][2:].split(' | ')[0],s.splitlines()[1:]) for s in Path('roteiro.md').read_text().strip().split('\n\n')]
def get_timing():
    data=json.load(open('piper-segments.json'))
    assert data['model_sha256']=='75e913eb463db0b6ac7ddf68d3e4c9ac19ace36dc3b710a81039b448352b8ffc', 'Modelo de voz diferente: revisar licença'
    expected=[line for _,lines in load_sections() for line in lines]
    assert [r['text'] for r in data['segments']]==expected
    duration=Path('voice-primary.pcm').stat().st_size/96000
    assert abs(duration-data['duration'])<0.001
    return data['segments'],duration
def captions(segments):
    out=[];last=0
    for seg in segments:
        if 'cues' in seg:
            for cue in seg['cues']:
                start=max(last,cue['start']);end=cue['end'];txt=cue['text'];out.append(f'{len(out)+1}\n{stamp(start)} --> {stamp(end)}\n'+textwrap.fill(txt,40,break_long_words=False)+'\n');last=end
            continue
        words=list(re.finditer(r'\S+',seg['text']))
        groups=[];group=[]
        for word in words:
            proposal=' '.join([x.group() for x in group+[word]])
            duration=seg['chars'][word.end()-1][2]-seg['chars'][(group[0] if group else word).start()][1]
            if group and (len(proposal)>70 or duration>4.8):
                groups.append(group);group=[]
            group.append(word)
            if word.group().endswith(('.','?','!')) and len(group)>=3:
                groups.append(group);group=[]
        if group: groups.append(group)
        for g in groups:
            start=max(last,seg['chars'][g[0].start()][1]);end=seg['chars'][g[-1].end()-1][2]
            if end<=start: continue
            txt=' '.join(w.group() for w in g);out.append(f'{len(out)+1}\n{stamp(start)} --> {stamp(end)}\n'+textwrap.fill(txt,36,break_long_words=False)+'\n')
            last=end
    Path('master-legendas.srt').write_text('\n'.join(out),encoding='utf8')
def assets():
    obj={}
    d=Path('artes');d.mkdir(exist_ok=True)
    for p in d.glob('*.jpg'):obj[p.stem]=Image.open(p).convert('RGB')
    return obj
def draw_card(base,size,head,sub,sec,mode,art):
    W,H=size;q=W/1920;im=ImageOps.fit(base,size,method=Image.Resampling.LANCZOS)
    if mode=='story':
        d=ImageDraw.Draw(im,'RGBA');d.rounded_rectangle((int(55*q),int(45*q),int(460*q),int(108*q)),radius=int(12*q),fill=(7,37,39,218));d.text((int(75*q),int(60*q)),'HISTÓRIA FICTÍCIA',font=font(int(31*q)),fill='#fff6e6');return im
    if mode=='wide':
        return im
    if mode=='detail':
        im=ImageOps.fit(base.crop((int(base.width*.12),int(base.height*.08),int(base.width*.93),int(base.height*.91))),size,method=Image.Resampling.LANCZOS)
        return im
    if mode=='end':
        # Preserve the right half as YouTube end-screen safe area.
        overlay=Image.new('RGBA',size);d=ImageDraw.Draw(overlay)
        d.rectangle((0,0,W,H),fill=(6,36,37,192));im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(im)
        d.text((int(100*q),int(170*q)),'MUDANÇA DE VIDA HOJE',font=font(int(32*q)),fill='#ffc260')
        for i,l in enumerate(textwrap.wrap('Sempre me chamam pra resolver…',22)):d.text((int(100*q),int((320+105*i)*q)),l,font=font(int(74*q)),fill='#fff6e6')
        return im
    # Graphic card: meaningful data on the left, distinct art framing on right.
    im=Image.new('RGB',size,'#09292b');d=ImageDraw.Draw(im)
    picture=ImageOps.fit(base,(int(W*.47),H),method=Image.Resampling.LANCZOS)
    im.paste(picture,(W-picture.width,0));d.rectangle((0,0,int(9*q),H),fill='#ffc260')
    d.text((int(82*q),int(95*q)),'MUDANÇA DE VIDA HOJE',font=font(int(30*q)),fill='#ffc260')
    d.line((int(82*q),int(152*q),int(800*q),int(152*q)),fill='#59787a',width=max(1,int(2*q)))
    small=(head.isdigit() or len(head)<9)
    d.text((int(82*q),int(205*q)),head,font=font(int((110 if small else 48)*q)),fill='#ffc260')
    wrap=27 if len(sub)>25 else 22
    lines=textwrap.wrap(sub,width=wrap,break_long_words=False)
    fsize=67 if len(lines)<4 else 56
    y=int((365 if small else 320)*q)
    for line in lines:
        while d.textlength(line,font=font(int(fsize*q)))>int(890*q):fsize-=2
        d.text((int(82*q),y),line,font=font(int(fsize*q)),fill='#fff6e6');y+=int((fsize+18)*q)
    if 'ilustrativo' in head.lower() or 'R$' in sub:
        d.text((int(82*q),int(918*q)),'*Antes de outras despesas, tributos e trabalho.',font=font(int(29*q),False),fill='#d3dedb')
    if sec==6 and ('R$ 240' in sub or 'R$ 70' in sub):
        sold=15 if 'R$ 70' in sub else 20
        for v in range(20):
            cx=int((86+(v%10)*78)*q);cy=int((715+(v//10)*70)*q);r=int(23*q)
            d.ellipse((cx,cy,cx+2*r,cy+2*r),fill='#ffc260' if v<sold else '#536669',outline='#92a39c',width=max(1,int(2*q)))
        d.text((int(82*q),int(858*q)),f'{sold} vendidas de 20 produzidas',font=font(int(31*q)),fill='#fff6e6')
    d.rectangle((int(82*q),int(1000*q),int(930*q),int(1008*q)),fill='#284a4c')
    d.rectangle((int(82*q),int(1000*q),int((82+848*(sec+1)/15)*q),int(1008*q)),fill='#ffc260')
    return im
def build_timeline(segments,duration):
    direction=json.load(open('direcao.json'));timeline=[]
    frames=round(duration*FPS)
    for k,s in enumerate(segments):
        a=round(s['start']*FPS) if k else 0;b=round(segments[k+1]['start']*FPS) if k+1<len(segments) else frames
        sec=s['sec'];pi=s['para'];spec=direction[sec];head,sub=spec['cards'][pi]
        art=spec['art']
        if sec==0:art=['factory','order','factory','notebook','factory'][pi]
        if sec==9:art=['notebook','order','notebook','ai','ai','notebook','consulting'][pi]
        if sec==14:art=['delivery','delivery','portrait'][pi]
        # Cut at a spoken clause, not a fixed caption interval.
        candidates=([round(c['end']*FPS) for c in s['cues'] if a+FPS*3<round(c['end']*FPS)<b-FPS*3] if 'cues' in s else [round(c[2]*FPS) for c in s['chars'] if c[0] in ',.?!' and a+FPS*3<round(c[2]*FPS)<b-FPS*3])
        boundaries=[a]
        while b-boundaries[-1]>FPS*9:
            target=boundaries[-1]+FPS*6
            options=[c for c in candidates if boundaries[-1]+FPS*3<=c<=min(b-FPS*3,boundaries[-1]+FPS*9)]
            chosen=min(options,key=lambda c:abs(c-target)) if options else target
            boundaries.append(chosen)
        boundaries.append(b)
        for j,(start,end) in enumerate(zip(boundaries,boundaries[1:])):
            mode=('card' if ((pi==0 and j==0 and sec>0 and sec<14) or (j==len(boundaries)-2 and (sec>0 and sec<14 and pi!=0 or sec==0 and pi==4))) else ('wide' if j%2==0 else 'detail'))
            if sec in range(2,10) and pi==2:mode='card' if j==len(boundaries)-2 else 'wide'
            if sec==14 and pi==2 and j==len(boundaries)-2:mode='end'
            shot_art='order' if sec==0 and pi==0 and j>0 else art
            if sec==0 and pi==0:mode='story' if j==0 else 'wide'
            timeline.append(dict(start=start,end=end,art=shot_art,mode=mode,head=head,sub=sub,sec=sec,para=pi))
    assert timeline[0]['start']==0 and timeline[-1]['end']==frames
    assert all(timeline[i]['end']==timeline[i+1]['start'] for i in range(len(timeline)-1))
    return timeline
def music(duration):
    sr=48000;total=round(duration*sr);out=np.zeros(total,dtype=np.float32);rng=np.random.default_rng(21)
    # Original score: four voiced chords, subtle harmonic pad, spaced plucks.
    chords=[[130.81,164.81,196.00,261.63],[110,130.81,164.81,220],[87.31,130.81,174.61,220],[98,146.83,196,246.94]]
    for i,a in enumerate(range(0,total,sr*8)):
        end=min(total,a+sr*9);t=np.arange(end-a,dtype=np.float64)/sr;env=np.minimum(1,t/1.1)*np.minimum(1,(len(t)/sr-t)/1.2)
        mixed=sum(.012*np.sin(2*np.pi*f*t+float(rng.random()))+.0035*np.sin(2*np.pi*f*2*t) for f in chords[i%4])
        for j,f in enumerate(chords[i%4]):
            tt=t-j*1.35;mask=tt>=0;pl=np.where(mask,np.exp(-2.3*np.maximum(tt,0))*np.minimum(1,np.maximum(tt,0)*18),0)
            mixed+=.014*pl*np.sin(2*np.pi*f*2*t)
        out[a:end]+=(env*mixed).astype(np.float32)
    out*=np.minimum(1,np.arange(total)/sr/2).astype(np.float32);out*=np.minimum(1,(total-np.arange(total))/sr/3).astype(np.float32)
    with wave.open('trilha-original.wav','wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
def audio(duration):
    with open('voz-bruta.pcm','wb') as o:
        for p in ['voice-primary.pcm']:
            with open(p,'rb') as f:shutil.copyfileobj(f,o)
    music(duration)
    run(['ffmpeg','-y','-v','error','-f','s16le','-ar','48000','-ac','1','-i','voz-bruta.pcm','-i','trilha-original.wav','-filter_complex','[0:a]adeclip,highpass=f=70,acompressor=threshold=0.12:ratio=2.3:attack=15:release=150,volume=0.85,asplit=2[v][sc];[1:a]volume=0.34[m];[m][sc]sidechaincompress=threshold=0.025:ratio=6:attack=15:release=400[duck];[v][duck]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[a]','-map','[a]','-ac','2','-c:a','pcm_s16le','mix.wav'])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--width',type=int,default=1920,choices=[1280,1920,3840]);ap.add_argument('--prepare-only',action='store_true');ap.add_argument('--render-only',action='store_true');ap.add_argument('--refresh',default='',help='Lista de índices para atualizar; reutiliza demais segmentos existentes.');args=ap.parse_args()
    W=args.width;H=W*9//16;segments,duration=get_timing();timeline=build_timeline(segments,duration)
    captions(segments)
    chapters=[]
    for s in segments:
        if s['para']==0:
            t=int(s['start']) if s['sec'] else 0;chapters.append(f'{t//60:02}:{t%60:02} {s["title"]}')
    Path('master-capitulos.txt').write_text('\n'.join(chapters)+'\n')
    Path('timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2))
    if not args.render_only:audio(duration)
    if args.prepare_only:return
    out=Path(f'clips-{W}');out.mkdir(exist_ok=True)
    def render(item):
        i,s=item;n=s['end']-s['start'];existing=out/f'{i:04}.mp4'
        if args.refresh and i not in {int(x) for x in args.refresh.split(',')} and existing.exists() and existing.stat().st_size>1000:return existing
        still=draw_card(Image.open(Path('artes')/(s['art']+'.jpg')).convert('RGB'),(W,H),s['head'],s['sub'],s['sec'],s['mode'],s['art']);jpg=out/f'{i:04}.jpg';still.save(jpg,quality=92)
        dst=out/f'{i:04}.mp4'
        if s['mode'] in ('wide','detail','story'):
            # Smooth, restrained camera motion on still illustrations, not simulated live action.
            z=f'1.015+0.045*on/{max(1,n-1)}' if i%2==0 else f'1.06-0.045*on/{max(1,n-1)}'
            vf=f"scale={W*2}:-1,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS},format=yuv420p"
        else:vf=f'fps={FPS},format=yuv420p'
        cmd=['ffmpeg','-y','-v','error','-filter_threads','1']
        if s['mode'] not in ('wide','detail','story'):cmd+=['-loop','1','-framerate',str(FPS)]
        cmd+=['-i',str(jpg),'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','ultrafast' if W==3840 else 'veryfast','-crf','24' if W==3840 else '23','-threads','2','-pix_fmt','yuv420p','-an',str(dst)]
        run(cmd);return dst
    with concurrent.futures.ThreadPoolExecutor(max_workers=4 if W<3840 else 2) as ex:
        paths=[]
        for r in ex.map(render,enumerate(timeline)):paths.append(r)
    lst=out/'list.txt';lst.write_text('\n'.join(f"file '{p.name}'" for p in paths)+'\n')
    master=f'EP001-master-{W}x{H}.mp4'
    run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(lst),'-i','mix.wav','-i','master-legendas.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=por','-disposition:s:0','default','-movflags','+faststart','-t',str(round(duration*FPS)/FPS),master])
    print(master,Path(master).stat().st_size,flush=True)
if __name__=='__main__':main()
