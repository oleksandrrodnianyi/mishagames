# Step 1 of 2: speaks every sentence (3 words and more) slowly, keeps the raw sound in ~/raw. Run as: phrases_raw.py 0 & phrases_raw.py 1
import sherpa_onnx,numpy as np,json,os,sys
H='/root/';m=H+'art/kokoro-multi-lang-v1_0/';os.makedirs('/root/raw',exist_ok=True)
t=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',lexicon=H+'art/lex.txt'),num_threads=2)))
L=[s for s in json.load(open(H+'v2/lines.json')) if len(s.split())>2];I=int(sys.argv[1])
for j,s in enumerate(L):
    if j%2!=I:continue
    q=s if s[-1] in '.!?' else s+','
    x=np.array(t.generate('Hello, take a look; '+q[0]+q[1:].replace('! ',', ').replace('. ',', '),sid=3,speed=.64).samples,dtype=np.float32);np.save(f'/root/raw/{j}.npy',x)
print('done')
