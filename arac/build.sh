#!/bin/bash
set -e
cd /home/claude/w && python3 donustur.py /home/claude/cagataygulumser/gunes-optik /home/claude/sahan-optik 2cece1b >/dev/null
cd /home/claude/w2 && python3 yeni.py /home/claude/sahan-optik/tema.xml /home/claude/sahan-optik/tema.xml >/dev/null && python3 ozgun.py /home/claude/sahan-optik/tema.xml /home/claude/sahan-optik/tema.xml 2cece1b && python3 renk.py /home/claude/sahan-optik/tema.xml
cd /home/claude/sahan-optik && python3 - <<'PY'
import re,subprocess,xml.dom.minidom as md
md.parse('tema.xml')
s=open('tema.xml',encoding='utf8').read()
sc=re.findall(r'<script>//<!\[CDATA\[\n(.*?)\n//\]\]></script>',s,re.S)
for i,x in enumerate(sc):
    open(f'/tmp/s{i}.js','w').write(x); r=subprocess.run(['node','--check',f'/tmp/s{i}.js'],capture_output=True,text=True); print('js',i,r.returncode,r.stderr[:300])
css=re.search(r'<b:skin><!\[CDATA\[(.*?)\]\]></b:skin>',s,re.S).group(1)
fonts="@font-face{font-family:Sora;src:url(Sora.ttf);font-weight:100 800}@font-face{font-family:Manrope;src:url(Manrope.ttf);font-weight:200 800}@font-face{font-family:Fraunces;src:url(Fraunces.ttf);font-weight:100 900}@font-face{font-family:Fraunces;font-style:italic;src:url(FrauncesI.ttf);font-weight:100 900}@font-face{font-family:Caveat;src:url(Caveat.ttf);font-weight:400 700}"
js=[re.sub(r'https://cdn\.jsdelivr\.net/gh/cagataygulumser/sahan-optik@[0-9a-f]+/','repo/',x) for x in sc]
open('/home/claude/w/prev/index.html','w',encoding='utf8').write(f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><style>{fonts}{css}.rv{{opacity:1!important;transform:none!important}}*{{animation:none!important}}#ck{{display:none!important}}</style></head><body><div id='app'></div><script>{js[0]}</script><script>{js[1]}</script></body></html>")
PY
