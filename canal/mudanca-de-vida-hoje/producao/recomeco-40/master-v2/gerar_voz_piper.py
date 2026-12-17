"""Síntese local reproduzível; modelo Faber atualizado (cartão hifi_tts_92).
O áudio é gerado por cláusula: os limites de legenda são medidos, não distribuídos.
"""
from pathlib import Path
import re,json,hashlib
import numpy as np
from piper_tts import PiperVoice,SynthesisConfig
from scipy.signal import resample_poly
from render_master import load_sections
root=Path(__file__).resolve().parent
import os;os.chdir(root)
model=Path('model/pt_BR-faber-medium.onnx')
card=Path('model/MODEL_CARD').read_text()
assert 'hifi_tts_92' in card and 'CC0' in card and 'lessac' not in card
voice=PiperVoice.load(model)
conf=SynthesisConfig(length_scale=1.03,noise_scale=.5,noise_w_scale=.333,volume=.85,normalize_audio=True,sentence_silence=0)
def phrases(text):
    # Sentence punctuation and explicit clause boundaries; if the remainder is too long,
    # prefer comma, conjunction or word boundary. All text remains unchanged.
    sentences=re.split(r'(?<=[.!?])\s+',text);out=[]
    for sentence in sentences:
        while len(sentence)>80:
            matches=list(re.finditer(r'[,;:]\s+|\s+(?=(?:e|mas|porque|para|quando|que|se)\s)',sentence[:81]))
            at=next((m.end() if m.group()[0] in ',;:' else m.start() for m in reversed(matches) if m.start()>=28),None)
            if at is None:at=sentence.rfind(' ',0,78)
            if at<=0:at=78
            out.append(sentence[:at].strip());sentence=sentence[at:].strip()
        if sentence:out.append(sentence)
    assert ' '.join(out)==text
    return out
offset=0;segments=[];sr=48000
with open('voice-primary.pcm','wb') as output:
    for si,(name,paragraphs) in enumerate(load_sections()):
        for pi,line in enumerate(paragraphs):
            cues=[];start=offset/sr
            for phrase in phrases(line):
                arrs=[]
                for chunk in voice.synthesize(phrase,syn_config=conf):
                    arrs.append(chunk.audio_float_array.astype(np.float32))
                assert arrs
                a=np.concatenate(arrs)
                # Preserve phonemes; remove only excessive edge silence.
                active=np.flatnonzero(np.abs(a)>0.002)
                if len(active):a=a[max(0,active[0]-1102):min(len(a),active[-1]+2205)]
                a=resample_poly(a,320,147)
                b=np.clip(a,-1,1);n=len(b);cues.append(dict(text=phrase,start=offset/sr,end=(offset+n)/sr))
                output.write((b*32767).astype('<i2').tobytes());offset+=n
                pad=round(sr*(.12 if not phrase.endswith(('.','?','!')) else .20));output.write(b'\0\0'*pad);offset+=pad
            segments.append(dict(sec=si,para=pi,title=name,text=line,start=start,end=offset/sr,cues=cues))
            pad=round(sr*(.13 if pi<len(paragraphs)-1 else .30));output.write(b'\0\0'*pad);offset+=pad
            print(si,pi,round(offset/sr,2),flush=True)
Path('piper-segments.json').write_text(json.dumps(dict(segments=segments,duration=offset/sr,model_sha256=hashlib.sha256(model.read_bytes()).hexdigest(),settings=vars(conf)),ensure_ascii=False,indent=2))
