import sherpa_onnx,json,base64,subprocess,imageio_ffmpeg,numpy as np,sys
D='/root/art/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
rd=lambda f:json.loads(open(f).read()[13:].strip().rstrip(';'));n=rd(sys.argv[1]);ff=imageio_ffmpeg.get_ffmpeg_exe()
for k in sys.argv[2:]:
  k=k.lower();ks=[k] if k in n else [q for q in n if k in q]
  for q in ks:
    x=np.frombuffer(subprocess.run([ff,'-loglevel','error','-i','-','-f','f32le','-ar','16000','-ac','1','-'],input=base64.b64decode(n[q]),capture_output=True).stdout,dtype=np.float32)
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),x,np.zeros(6000,np.float32)]));r.decode_stream(s);print(repr(q),'->',s.result.text,round(len(x)/16000,2))
