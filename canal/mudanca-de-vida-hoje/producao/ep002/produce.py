from pathlib import Path
import json, os, re, wave, math, hashlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from piper_tts import PiperVoice,SynthesisConfig
root=Path(__file__).resolve().parent
model=root.parent/'model/pt_BR-faber-medium.onnx'
assert 'CC0' in (model.parent/'MODEL_CARD').read_text()
voice=PiperVoice.load(model)
conf=SynthesisConfig(length_scale=1.02,noise_scale=.5,noise_w_scale=.333,volume=.85)
sr=22050
sections=json.loads((root/'narracao.json').read_text())
def run(args): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def split(s):
 out=[]
 for sentence in re.split(r'(?<=[.!?])\s+',s):
  while len(sentence)>78:
   b=sentence.rfind(' ',0,79); b=b if b>0 else 78
   out.append(sentence[:b].strip());sentence=sentence[b:].strip()
  if sentence:out.append(sentence)
 return out
def stamp(t):
 m=round(t*1000);h,m=divmod(m,3600000);n,m=divmod(m,60000);s,m=divmod(m,1000);return f'{h:02}:{n:02}:{s:02},{m:03}'
def wav(path,a,rate): 
 with wave.open(str(path),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
def narration(texts,out):
 chunks=[]; cues=[]; durations=[]; offset=0
 for i,text in enumerate(texts):
  start=offset
  for phrase in split(text):
   a=np.concatenate([c.audio_float_array for c in voice.synthesize(phrase,syn_config=conf)]).astype(np.float32)
   active=np.flatnonzero(np.abs(a)>.003)
   if active.size:a=a[max(0,active[0]-500):min(len(a),active[-1]+1300)]
   cues.append((offset/sr,(offset+len(a))/sr,phrase));chunks.append(a);offset+=len(a)
   pad=np.zeros(round(sr*(.22 if phrase.endswith(('.', '?','!')) else .10)),dtype=np.float32);chunks.append(pad);offset+=len(pad)
  pad=np.zeros(round(sr*.30),dtype=np.float32);chunks.append(pad);offset+=len(pad)
  durations.append((offset-start)/sr)
  print('voz',i,round(durations[-1],2),flush=True)
 a=np.concatenate(chunks);wav(root/f'{out}-voz.wav',a,sr)
 (root/f'{out}.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{t}' for i,(a,b,t) in enumerate(cues))+'\n')
 return durations,len(a)/sr
def music(dur,out):
 rate=22050;n=int((dur+1)*rate);a=np.zeros(n,dtype=np.float32)
 chords=[[130.81,164.81,196.00],[110,130.81,164.81],[87.31,130.81,174.61],[98,146.83,196]]
 for i,start in enumerate(range(0,n,rate*8)):
  k=min(rate*10,n-start);t=np.arange(k)/rate
  envelope=np.minimum(1,t/1.5)*np.minimum(1,(k/rate-t)/2)
  mix=sum(np.sin(2*np.pi*f*t+0.1*np.sin(2*np.pi*.19*t))+.14*np.sin(2*np.pi*f*2*t) for f in chords[i%4])/3
  a[start:start+k]+=(.035*envelope*mix).astype(np.float32)
 wav(root/f'{out}-trilha.wav',a,rate)
def video(texts,out,art_ids,vertical=False):
 ds,dur=narration(texts,out);music(dur,out)
 w,h=(1080,1920) if vertical else (1920,1080)
 fps=24;pieces=[];actual=0
 for i,(d,art) in enumerate(zip(ds,art_ids)):
  frames=math.ceil(d*fps);actual+=frames/fps
  # create framing with alternating gradual zoom; original art is preserved.
  target=root/f'{out}-{i:02}.mp4';pieces.append(target)
  img=root/'artes'/f'{art:02}.png'
  # pre-scale to high resolution, crop to aspect ratio before pan
  zoom="1.025+0.075*(1-cos(2*PI*on/192))/2"
  if vertical: pre=f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840:(iw-ow)*{[.92,.25,.42][i]}:0"
  else: pre="scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440"
  vf=f"{pre},zoompan=z='{zoom}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s={w}x{h}:fps={fps},format=yuv420p"
  run(['-i',img,'-vf',vf,'-frames:v',frames,'-an','-c:v','libx264','-preset','ultrafast','-crf','24','-threads','4',target]);print('cena',i,flush=True)
 con=root/f'{out}-concat.txt';con.write_text('\n'.join(f"file '{p.name}'" for p in pieces)+'\n')
 srt=root/f'{out}.srt';style="FontName=DejaVu Sans,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H0015191C,BorderStyle=1,Outline=2,Shadow=1,MarginV=20,Alignment=2"
 if vertical:style="FontName=DejaVu Sans,FontSize=12,PrimaryColour=&H00FFFFFF,OutlineColour=&H0015191C,BorderStyle=1,Outline=2,Shadow=1,MarginV=37,Alignment=2"
 final=root/f'{out}.mp4'
 af="[1:a]volume=1.2[v];[2:a]volume=0.40[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=9[a]"
 run(['-f','concat','-safe','0','-i',con,'-i',root/f'{out}-voz.wav','-i',root/f'{out}-trilha.wav','-vf',f"subtitles={srt}:force_style='{style}'",'-filter_complex',af,'-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-threads','4','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-shortest',final])
 print('FINAL',final,round(dur,2),flush=True)
def thumb():
 img=Image.open(root/'artes/00.png').convert('RGB'); from PIL import ImageOps
 img=ImageOps.fit(img,(1280,720),centering=(.5,.5)).convert('RGBA')
 ov=Image.new('RGBA',img.size);d=ImageDraw.Draw(ov)
 for x in range(830):d.line((x,0,x,720),fill=(10,17,22,int(211*(1-x/830)**.65)))
 img=Image.alpha_composite(img,ov);d=ImageDraw.Draw(img)
 font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
 f=ImageFont.truetype(font,79);f2=ImageFont.truetype(font,76)
 d.text((62,340),'JANEIRO',font=f,fill='white',stroke_width=3,stroke_fill='#141414');d.text((62,433),'SEM SUSTO',font=f2,fill='#ffd34c',stroke_width=3,stroke_fill='#141414')
 img.convert('RGB').save(root/'EP002-thumbnail.jpg',quality=93)
if __name__=='__main__':
 import sys
 thumb()
 if 'short' in sys.argv:video(['Antes de outra compra, abra o calendário de janeiro. Anote as contas que vencem antes do próximo pagamento.','Separe o que é essencial, depois confira o saldo. Se não sobrar nada, não force uma meta de economia.','O importante é enxergar o mês inteiro antes de decidir. Qual conta chega primeiro na sua casa?'],'S02-revisao',[0,2,4],True)
 else:video(sections,'EP002-revisao',[0,1,2,3,4,5])
