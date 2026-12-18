"""Ajusta o ritmo da montagem local e recalcula os tempos."""
from pathlib import Path
import re, json, subprocess, os
os.chdir(Path(__file__).parent)
rate=1.28
def timing(m):
    h,mi,s,ms=map(int,m.groups())
    seconds,ms=divmod(round((((h*60+mi)*60+s)*1000+ms)/rate),1000)
    return f'{seconds//3600:02}:{seconds//60%60:02}:{seconds%60:02},{ms:03}'
def chapter(m):
    a,b=map(int,m.groups())
    x=int((a*60+b)/rate)
    return f'{x//60:02}:{x%60:02}'
for name,pattern,fn in [('legendas.srt',r'(\d\d):(\d\d):(\d\d),(\d\d\d)',timing),('capitulos.txt',r'^(\d\d):(\d\d)',chapter)]:
    x=Path(name).read_text(encoding='utf8')
    Path('corte-'+name).write_text(re.sub(pattern,fn,x,flags=re.M),encoding='utf8')
subprocess.run(['ffmpeg','-y','-v','error','-itsscale',str(1/rate),'-i','previa.mp4','-i','audio/voz.wav','-i','corte-legendas.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-af',f'atempo={rate}','-c:a','aac','-b:a','96k','-c:s','mov_text','-metadata:s:s:0','language=por','-disposition:s:0','default','-movflags','+faststart','recomeco-40.mp4'],check=True)
s=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json','recomeco-40.mp4']))['streams']
print([(x['codec_name'],x['duration']) for x in s],Path('recomeco-40.mp4').stat().st_size)
assert [x['codec_name'] for x in s]==['h264','aac','mov_text']
assert max(float(x['duration']) for x in s)-min(float(x['duration']) for x in s)<.35
assert 600<float(s[0]['duration'])<900
