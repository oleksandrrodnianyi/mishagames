# Step 2 of 2: cuts the lead-in off (the cut is checked by speech recognition), sets the tempo, writes ~/raw/clips<i>.json. Run as: phrases_cut.py 0 4 & ... 3 4, then merge the parts into js/voice.js
import difflib,sherpa_onnx,numpy as np,json,sys,os,re,subprocess,base64,imageio_ffmpeg
import sherpa_onnx,numpy as np,json
D='/root/art/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
def asr(x):
    y=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32);s=R.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),y,np.zeros(6000,np.float32)]));R.decode_stream(s);return s.result.text
ff=imageio_ffmpeg.get_ffmpeg_exe();L=[s for s in json.load(open('/root/v2/lines.json')) if len(s.split())>2];I,N=int(sys.argv[1]),int(sys.argv[2]);out={}
c=lambda s:re.sub('[^a-z ]','',s.lower()).strip()
for j,s in enumerate(L):
    f=f'/root/raw/{j}.npy'
    if j%N!=I or not os.path.exists(f):continue
    x=np.load(f);x=x/np.abs(x).max();r=np.array([np.sqrt((x[i:i+240]**2).mean()) for i in range(0,len(x)-240,240)])
    # the lead-in is not always equally long: try every pause, keep the cut that is recognised best
    raw=x;best=None;G=[]
    i=115
    while i<min(len(r)-40,262):
        if r[i]<.03 and r[i-1]>=.03:
            n=i
            while n<len(r) and r[n]<.03:n+=1
            if n-i>=4:G.append(i)
            i=n
        i+=1
    for g in G[::-1]:
        on=g+int(np.argmax(r[g:]>.1));lo=[i for i in range(g,on) if r[i]<.012];k=max(lo[-1]+1 if lo else g,on-14)
        if k-g<14:k+=max(0,min(5,on-k-1))
        if best and best[1]==k:continue
        t=asr(raw[max(0,k-1)*240:]);sc=difflib.SequenceMatcher(None,c(t),c(s)).ratio()
        if not best or sc>best[0]:best=(sc,k,g,on,t)
        if sc==1:break
    sc,k,g,on,_=best
    x=x[max(0,k-1)*240:].copy();x[:240]*=np.linspace(0,1,240);e=np.where(np.abs(x)>.014)[0];x=x[:e[-1]+1800];x=x/np.abs(x).max()*.85;x[-600:]*=np.linspace(1,0,600);x=x.astype(np.float32)
    w=len(s.split());d=(len(x)-1800)/24000;tp=min(1,max(.72,d/(w*60/(122 if w<7 else 140))))
    q=f'/root/art/vo/r{j}.mp3';subprocess.run([ff,'-y','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={tp:.3f}','-b:a','48k','-ar','24000',q],input=x.tobytes(),check=True);out[s.lower()]=base64.b64encode(open(q,'rb').read()).decode()
    y=np.frombuffer(subprocess.run([ff,'-loglevel','error','-i',q,'-f','f32le','-ar','24000','-ac','1','-'],capture_output=True).stdout,dtype=np.float32);t=asr(y)
    if c(t)!=c(s):print(j,repr(s),'->',t,'g',g,'k',k,'on',on,round(len(y)/24000,2),round(tp,2))
json.dump(out,open(f'/root/raw/clips{I}.json','w'));print(len(out))
