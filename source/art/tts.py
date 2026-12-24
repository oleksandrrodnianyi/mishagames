import sherpa_onnx,soundfile as sf,time
m='kokoro-multi-lang-v1_0/'
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',lexicon=m+'lexicon-us-en.txt'),num_threads=2))
t=sherpa_onnx.OfflineTts(c);print(t.num_speakers,t.sample_rate)
a=time.time()
for x in('B.','A','cat','Where is the cat?','Great job!'):
    g=t.generate(x,sid=3,speed=.88);print(x,len(g.samples)/g.sample_rate,time.time()-a)
