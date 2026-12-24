import sherpa_onnx,numpy as np,json,subprocess,base64,os,sys,imageio_ffmpeg
from concurrent.futures import ThreadPoolExecutor
H=os.path.expanduser('~/');m=H+'art/kokoro-multi-lang-v1_0/';os.makedirs(H+'art/vo',exist_ok=True)
t=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',lexicon=H+'art/lex.txt'),num_threads=2)))
L=json.load(open(H+'v2/lines.json'));ff=imageio_ffmpeg.get_ffmpeg_exe();out={}
SP={c:'letter'+c.lower()+'zz.' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'};SP['yo-yo']='yo yo.'
def enc(x,n):
    p=H+f'art/vo/{n}.mp3';subprocess.run([ff,'-y','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af','atempo=0.7','-b:a','48k','-ar','24000',p],input=x.tobytes(),check=True);return base64.b64encode(open(p,'rb').read()).decode()
T=[a for a in sys.argv[1:] if a not in('--words','--new')]
OLD=json.loads(open(H+'v2/js/voice.js').read()[13:].strip().rstrip(';')) if '--new' in sys.argv else {} # --new: record only lines that are not in voice.js yet
def word(q):
    # single words: a lead-out keeps the start clean; cut at the 't' closure of 'take', about 0.8 s before the end
    x=np.array(t.generate(q[0].upper()+q[1:]+'; take a look.',sid=3,speed=.86).samples,dtype=np.float32);x=x/np.abs(x).max();f=240
    r=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,len(x)-f,f)]);N=len(r);m=np.convolve(r,np.ones(3)/3,'same')
    e=N-88+int(np.argmin(m[N-88:N-70]));z=np.array([(np.diff(np.sign(x[i:i+f]))!=0).mean() for i in range(0,len(x)-f,f)])
    k=q[6].upper() if q.startswith('letter') else q[0].upper();lt=q.startswith('letter')
    if lt or not q.endswith(('f','s','x','h','ce','ge','ve','se','fe')):
        lo=[i for i in range(N-92,N-70) if r[i]<.055];e=lo[0]+1 if lo else e
    if q[-1].lower() in 'td' or q.endswith('te'):
        b=e+int(np.argmax(r[e:e+7]));e=b+1+int(np.argmin(r[b+1:b+6]))
    a=int(np.argmax(r>.02))
    if (k in 'SC' and not lt or lt and k=='C') and q[:2].lower() not in('ca','co','cu','cr','cl'):
        h=[i for i in range(a,a+14) if z[i]>.2 and z[i+1]>.2];a=h[0] if h else a
    elif k in ('BDGJVZ' if lt else 'BDGJVZR'):
      for i in range(a+3,a+17): # an extra 'uh' before a voiced sound: peak, dip, rise
        pk=r[a:i].max()
        if pk>.12 and r[i]<.62*pk and r[i:i+14].max()>1.5*r[i] and r[i:i+14].max()>.8*pk:a=i+int(np.argmin(r[i:i+8])) if k in 'BDG' else i;break
    a=max(0,a-1);y=x[a*f:e*f].copy();y[:200]*=np.linspace(0,1,200);
    # words that end in an open sound fade out softly, or the cut is heard as a 't'
    soft=(k not in 'FHLMNSX') if lt else q[-1].lower() in 'aeiouylrnmw' and not q.endswith(('ke','te','pe','ce','ge','ve','se','fe','de','be'))
    d=1900 if soft else 400;y=y[:len(y)-(300 if soft else 0)];y[-d:]*=np.linspace(1,0,d)**1.3
    if T:print(q,a,e,N,(r[a:e:2]*1000).astype(int).tolist())
    return np.concatenate([y/np.abs(y).max()*.85,np.zeros(1200,np.float32)])
for n,s in enumerate(L):
    if T and s not in T:continue
    if s.lower() in OLD:out[s.lower()]=OLD[s.lower()];continue
    q=SP.get(s,s);q=q if q[-1] in '.!?' else q+('.' if len(q.split())<2 or q in('ice cream','party hat') else ',')
    if len(q.split())<3 and q[-1] not in '!?':out[s.lower()]=enc(word(q.strip('.,')),n);continue
    if '--words' in sys.argv:out[s.lower()]=base64.b64encode(open(H+f'art/vo/{n}.mp3','rb').read()).decode();continue
    # Kokoro adds a short 'uh' at the very start, so speak a lead-in first and cut it off at the pause after it
    x=np.array(t.generate('Hello, take a look; '+q[0]+q[1:].replace('! ',', ').replace('. ',', '),sid=3,speed=.86).samples,dtype=np.float32)
    f=240;x=x/np.abs(x).max();r=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,len(x)-f,f)]);z=np.array([(np.diff(np.sign(x[i:i+f]))!=0).mean() for i in range(0,len(x)-f,f)])
    p=74;p=next(i for i in range(74,len(r)) if r[i]>.4*r[:70].max());g=next(i for i in range(p,len(r)) if r[i]<.03);on=g+int(np.argmax(r[g:]>.1));lo=[i for i in range(g,on) if r[i]<.012];k=max(lo[-1]+1 if lo else g,on-14)
    if k-g<10:k+=max(0,min(4,on-k-1)) # skip the click of the 'k' in 'look'
    if T:print(s,g*10,k*10,on*10,(r[p-4:on+8]*1000).astype(int).tolist())
    x=x[max(0,k-1)*f:].copy();x[:240]*=np.linspace(0,1,240);e=np.where(np.abs(x)>.014)[0];x=x[:e[-1]+1800];x=x/np.abs(x).max()*.85;x[-600:]*=np.linspace(1,0,600);out[s.lower()]=enc(x.astype(np.float32),n)
if T:sys.exit()
open(H+'v2/js/voice.js','w').write('window.VOICE='+json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('","','",\n"')+';\n');print(len(out),os.path.getsize(H+'v2/js/voice.js'))
