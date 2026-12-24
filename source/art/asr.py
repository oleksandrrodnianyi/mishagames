import sys,sherpa_onnx,json,base64,subprocess,imageio_ffmpeg,numpy as np,re
D='/root/art/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
rd=lambda f:json.loads(open(f).read()[13:].strip().rstrip(';'))
n=rd('/root/v2/js/voice.js');o=rd('/tmp/voice_old.js');ff=imageio_ffmpeg.get_ffmpeg_exe();print('old kept',all(n.get(k)==v for k,v in o.items()))
c=lambda s:re.sub('[^a-z ]','',s.lower()).strip()
I,N=(int(a) for a in (sys.argv[1] if len(sys.argv)>1 else '0/1').split('/')) # asr.py 0/2: only a half
for j,k in enumerate([k for k in n if o.get(k)!=n[k]]):
  if j%N!=I:continue
  x=np.frombuffer(subprocess.run([ff,'-loglevel','error','-i','-','-f','f32le','-ar','16000','-ac','1','-'],input=base64.b64decode(n[k]),capture_output=True).stdout,dtype=np.float32)
  x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(6000,np.float32)]);s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s)
  t=s.result.text
  if c(t)!=c(k):print(repr(k),'->',t,round(len(x)/16000-.6,2))
