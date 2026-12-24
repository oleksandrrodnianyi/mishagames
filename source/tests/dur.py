import json,base64,subprocess,imageio_ffmpeg,sys
from concurrent.futures import ThreadPoolExecutor
ff=imageio_ffmpeg.get_ffmpeg_exe();rd=lambda f:json.loads(open(f).read()[13:].strip().rstrip(';'))
n=rd(sys.argv[1]);K=[k for k in n if not sys.argv[2:] or k in sys.argv[2:]]
def d(k):
    x=subprocess.run([ff,'-loglevel','error','-i','-','-f','s16le','-ar','8000','-ac','1','-'],input=base64.b64decode(n[k]),capture_output=True).stdout;return len(x)/16000
with ThreadPoolExecutor(4) as e:D=dict(zip(K,e.map(d,K)))
if sys.argv[2:]:print(D)
else:
    r=sorted((len(k.split())/v*60,k,round(v,2)) for k,v in D.items() if len(k.split())>=4);print('median wpm',r[len(r)//2],'max',r[-3:],'min',r[:2]);s=sorted((v,k) for k,v in D.items() if len(k.split())<2);print('single',s[len(s)//2],s[:3],s[-3:])
