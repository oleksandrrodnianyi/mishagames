"""Builds the copy for the link: the same code, but pictures are packed into js/picsN.js (a link may hold at most 256 files)."""
import base64, glob, os, re, shutil, sys
S = os.path.dirname(os.path.abspath(__file__)) + '/'
P = sys.argv[1].rstrip('/') + '/'
os.makedirs(P + 'a', exist_ok=True)
os.makedirs(P + 'js', exist_ok=True)
KEEP = ['a/balsamiq.woff2', 'a/fredoka.woff2', 'a/bg_meadow.webp', 'a/fox_wave.webp']
for f in KEEP + ['style.css', 'CREDITS.txt'] + ['js/' + os.path.basename(x) for x in glob.glob(S + 'js/*.js')]:
    shutil.copy(S + f, P + f)
pics = sorted(os.path.relpath(f, S) for f in glob.glob(S + 'a/**/*.webp', recursive=True))
pics = [f for f in pics if f not in KEEP]
n = 0
for i in range(0, len(pics), 60):
    n += 1
    rows = ['"%s":"data:image/webp;base64,%s"' % (f, base64.b64encode(open(S + f, 'rb').read()).decode()) for f in pics[i:i + 60]]
    open(P + 'js/pics%d.js' % n, 'w').write('/* pictures as data URIs: file name -> image */\nwindow.PICS=Object.assign(window.PICS||{},{\n' + ',\n'.join(rows) + '});\n')
c = open(S + 'js/core.js').read()
a = "const src=n=>`a/${n}.webp`,emo=e=>`a/e/${EMO[e]}.webp`;"
assert a in c
open(P + 'js/core.js', 'w').write(c.replace(a, "const pic=f=>window.PICS&&PICS[f]||f,src=n=>pic(`a/${n}.webp`),emo=e=>pic(`a/e/${EMO[e]}.webp`);"))
h = open(S + 'index.html').read().replace('<!--PWA-->\n', '')
h = h.replace('<script src="js/voice.js">', ''.join('<script src="js/pics%d.js"></script>' % (i + 1) for i in range(n)) + '<script src="js/voice.js">')
open(P + 'index.html', 'w').write(h)
print(n, 'picture files,', len(pics), 'pictures')
