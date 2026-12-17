"""Gate audiovisual técnico. Não substitui revisão humana de dicção/arte/licenças."""
from pathlib import Path
import argparse,subprocess,hashlib,json,re
from fractions import Fraction
from PIL import Image

def stamp(v):
 h,m,s,ms=map(int,re.split('[:,]',v));return h*3600+m*60+s+ms/1000
def run(args):
 return subprocess.run(args,text=True,capture_output=True,check=True)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('file',type=Path);ap.add_argument('--width',type=int,required=True);ap.add_argument('--decode',action='store_true');a=ap.parse_args()
 root=Path(__file__).resolve().parent
 ss=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(a.file)]).stdout)
 v,au,sub=ss['streams']
 assert v['codec_name']=='h264' and (v['width'],v['height'])==(a.width,a.width*9//16)
 assert Fraction(v['avg_frame_rate'])==24 and Fraction(v['r_frame_rate'])==24
 assert v['pix_fmt'] in ('yuv420p','yuvj420p') and au['codec_name']=='aac' and au['sample_rate']=='48000' and au['channels']==2
 assert sub['codec_name']=='mov_text'
 duration=float(v['duration']); assert abs(duration-float(au['duration']))<0.08 and 590<duration<620
 timeline=json.loads((root/'timeline.json').read_text());assert timeline[0]['start']==0 and timeline[-1]['end']==int(v['nb_frames'])
 assert all(x['end']==y['start'] and x['end']>x['start'] for x,y in zip(timeline,timeline[1:]))
 srt=(root/'master-legendas.srt').read_text();cues=re.findall(r'(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)',srt)
 t=0
 for st,en in cues:
  s,e=stamp(st),stamp(en);assert t<=s<e<=duration+.001;t=e
 spoken=json.loads((root/'piper-segments.json').read_text())
 assert len(cues)==sum(len(s['cues']) for s in spoken['segments'])
 for seg in spoken['segments']:
  assert ' '.join(c['text'] for c in seg['cues'])==seg['text']
 for p in (root/'thumbs'/'capa-A.jpg',root/'thumbs'/'capa-B.jpg'):
  with Image.open(p) as im:assert im.size==(1280,720);im.verify()
 if a.decode:
  run(['ffmpeg','-v','error','-threads','3','-i',str(a.file),'-map','0:v','-map','0:a','-f','null','-'])
 measure=run(['ffmpeg','-hide_banner','-i',str(a.file),'-map','0:a','-af','loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json','-f','null','-']).stderr
 loud=json.loads(measure[measure.rfind('{'):measure.rfind('}')+1])
 assert -18<=float(loud['input_i'])<=-14 and float(loud['input_tp'])<=-1
 with a.file.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
 report={'status':'PASS_TECNICO','file':a.file.name,'bytes':a.file.stat().st_size,'sha256':sha,'duration':duration,'resolution':[v['width'],v['height']],'pix_fmt':v['pix_fmt'],'color_range':v.get('color_range'),'fps':24,'frames':int(v['nb_frames']),'cuts':len(timeline),'cues':len(cues),'lufs':float(loud['input_i']),'dbtp':float(loud['input_tp']),'decoded':a.decode,'human_review':'PENDENTE'}
 print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
