#!/usr/bin/env python3
"""Şahan Optik 3. aşama: dergi düzeni, el işi dokunuşlar, Şahan'ın kendi kareleri.
Kullanım: ozgun.py GIRIS_TEMA CIKIS_TEMA FOTO_SHA"""
import re, sys, json

SRC, OUT, FSHA = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(SRC, encoding='utf8').read()
F = 'https://cdn.jsdelivr.net/gh/cagataygulumser/sahan-optik@%s/foto/' % FSHA

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

# markalar: Seçkin tarzı fotoğraflı kartlar
rep("""'<button data-b="'+esc(n)+'" class="'+(p.x?'plain':'')+'" aria-label="'+esc(n)+' modellerini göster"><span class="bt">'+(LG[n]?'<img class="bl" src="'+LG[n]+'" alt="">':'')+'<b>'+esc(n)+'</b><small>'+L.length+' model <i>→</i></small></span><span class="bi"><img loading="lazy" width="800" height="500" src="'+IMG+p.s+'-t.webp" alt=""></span></button>'""",
    """'<button data-b="'+esc(n)+'" class="mkc" aria-label="'+esc(n)+' modellerini göster"><span class="mkc-g"><img loading="lazy" width="800" height="500" src="'+IMG+p.s+'-t.webp" alt=""></span><span class="mkc-m"><small>'+(KO[n]||'Gözlük markası')+'</small><b lang="en">'+esc(n)+'</b><span>'+L.length+' model</span></span><span class="mkc-ok" aria-hidden="true">→</span></button>'""")
rep("var LG=window.GO_LOGOS||{};", "var LG=window.GO_LOGOS||{};var KO={'Arnette':'ABD · Kaliforniya','Burberry':'İngiltere · Londra','Carrera':'İtalya','Dsquared2':'İtalya · Milano','Emporio Armani':'İtalya · Milano','Ferrari':'İtalya · Maranello','Hawk':'Türkiye','Hermossa':'Türkiye','Hugo Boss':'Almanya','Lacoste':'Fransa · Paris','Miu Miu':'İtalya · Milano','Moschino':'İtalya · Milano','Osse':'Türkiye','Persol':'İtalya · Torino','Prada':'İtalya · Milano','Swarovski':'Avusturya','Tommy Hilfiger':'ABD · New York','Vogue':'İtalya'};")

# yazı tipleri + CSS
rep('family=Sora:wght@600;700;800&amp;', 'family=Sora:wght@600;700;800&amp;family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..600&amp;family=Caveat:wght@600;700&amp;')
rep(']]></b:skin>', open(sys.argv[0].replace('ozgun.py', 'ozgun.css'), encoding='utf8').read() + ']]></b:skin>')

UZ = '<svg class="uz" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true"><path d="M3 9C40 3 78 12 112 7s62-4 85 1" fill="none" stroke="#FF5A1F" stroke-width="4" stroke-linecap="round"/></svg>'
OK = '<svg class="ok" viewBox="0 0 90 60" aria-hidden="true"><path d="M82 6C58 4 26 16 14 46M14 46l13-8M14 46l-2-15" fill="none" stroke="#101223" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ERC = ('<svg class="erc" viewBox="0 0 320 90" fill="none" stroke="#101223" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
       '<path d="M4 82c28-3 52-10 78-28 14-10 24-30 40-38 8-4 13 6 21 4 10-3 15-16 27-14 15 3 22 26 40 40 26 19 60 31 106 36"/>'
       '<path d="M116 26l9 12 7-9 10 14M157 13l8 14 8-9 11 17" stroke="#FF5A1F"/></svg>')

def fig(cls, src, alt, cap, w=738, h=1310, lazy=True):
    return '<figure class="pl %s"><img %ssrc="%s%s.webp" width="%d" height="%d" alt="%s" /><figcaption>%s</figcaption></figure>' % (
        cls, 'loading="lazy" ' if lazy else 'fetchpriority="high" ', F, src, w, h, alt, cap)

m = re.search(r'document\.getElementById\("app"\)\.innerHTML=("(?:[^"\\]|\\.)*");', s)
h = json.loads(m.group(1))

def sub(start, end, new, src):
    i = src.index(start); j = src.index(end, i) + len(end)
    return src[:i] + new + src[j:]

# giriş
hero = ('<section class="hr"><div class="wrap hr-in">\n<div class="hr-t">\n' + ERC + '<p class="el hr-ek">Erciyes\'in eteğinde</p>\n'
        '<h1><span class="sr">Şahan Optik · Kayseri güneş gözlüğü, numaralı gözlük ve kontakt lens. </span>İki şube,<br />tek şehir: <em>Kayseri' + UZ + '</em></h1>\n'
        '<p class="hr-l">Yüzünüze, numaranıza ve gününüze uyanı birlikte buluruz. Acele yok; çayınız da bizden.</p>\n'
        '<div class="hr-c"><a class="btn btn-k" href="#koleksiyon">Koleksiyona göz atın</a><button class="btn btn-l" id="asb2">Bana uygun olanı bul</button></div>\n'
        '<p class="hr-s"><b id="bnc"></b><span>model</span><i></i><b id="bnm"></b><span>marka</span><i></i><b>2</b><span>şube</span></p>\n</div>\n'
        '<div class="hr-f nv" id="nv" role="img" aria-label="Erciyes Dağı; gözlük camının içinden net, dışından bulanık görünüyor">'
        '<div class="nv-k"><div class="nv-b"></div><div class="nv-s"></div>'
        '<svg class="nv-g" viewBox="-70 -32 140 64" aria-hidden="true"><defs><radialGradient id="nvp" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
        '<g fill="url(#nvp)"><circle cx="-28" cy="0" r="23"/><circle cx="28" cy="0" r="23"/></g>'
        '<g fill="none" stroke="#111" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="-28" cy="0" r="24"/><circle cx="28" cy="0" r="24"/><path d="M-4 -5Q0 -11 4 -5"/><path d="M-52 -8L-64 -14M52 -8L64 -14"/></g>'
        '<path d="M-4 -5Q0 -11 4 -5" fill="none" stroke="#D7192A" stroke-width="2.2" stroke-linecap="round"/></svg>'
        '<span class="nv-c"><b>Erciyes</b>Şahan Optik camından</span>'
        '</div>'
        '<svg class="nv-r" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="nvc" d="M60 60m-44 0a44 44 0 1 1 88 0a44 44 0 1 1-88 0"/></defs><circle cx="60" cy="60" r="58" fill="#D7192A"/>'
        '<text font-size="10" font-weight="700" fill="#fff" font-family="Manrope,system-ui,sans-serif"><textPath href="#nvc" textLength="270" lengthAdjust="spacing">ŞAHAN OPTİK · KAYSERİ · NET BAKIŞ ·</textPath></text>'
        '<g transform="translate(60 60) scale(.42)" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="-28" cy="0" r="24"/><circle cx="28" cy="0" r="24"/><path d="M-4 -5Q0 -12 4 -5"/></g></svg>'
        '<span class="el nv-n">camın içinden bakın</span>' + OK + '</div>\n</div></section>\n\n'
        '<section class="fs"><div class="wrap"><button id="hp"></button><div class="hpd" id="hpd"></div></div></section>')
h = sub('<section class="hr">', '</section>', hero, h)
h = sub('<section class="mq"', '</section>\n\n', '', h)

# üç başlık
h = h.replace('<i>01</i>', '<i>№ 1</i>').replace('<i>02</i>', '<i>№ 2</i>').replace('<i>03</i>', '<i>№ 3</i>')
assert h.count('<a class="kb kb3" href="#lens">') == 1
h = h.replace('<a class="kb kb3" href="#lens">', '<a class="kb kb3" href="#lens"><img class="kbi" loading="lazy" src="https://images.unsplash.com/photo-1599243315159-faa0eac09ec1?auto=format&amp;fit=crop&amp;w=900&amp;q=70" alt="" />')
h, nk = re.subn(r'(<img class="kbi"[^>]*/>)', r'<span class="kbf">\1</span>', h)
assert nk == 3, nk

# koleksiyon notu
a = '<div class="sec-h rv"><h2>Koleksiyon</h2>'
assert h.count(a) == 1
h = h.replace(a, '<div class="sec-h rv"><div class="kh"><h2>Koleksiyon</h2><span class="el">beğendiğinizi sorun, hemen dönelim</span></div>')

# neden
neden = ('<section class="wrap rv" id="neden"><div class="nd">\n' + fig('pl3', 'cay', 'Tezgâhta çay, güneş gözlüğü ve Şahan Optik kılıfı', 'masadaki her şey ikram') +
         '\n<div class="nd-t"><h2>Bizde işler <em>böyle</em> yürür</h2>\n<ol>'
         '<li><b>Çay demli, ikram bizden</b><p>Masada gördüğünüz her şey ikramımızdır. Acele etmeden bakın.</p></li>'
         '<li><b>Önce yüzünüze bakarız</b><p>Gözlük seçmek tarz kadar yüz şekli ve ölçü işidir; birlikte deneriz.</p></li>'
         '<li><b>Fiyatı tek mesajla söyleriz</b><p>WhatsApp\'tan yazın; fiyat ve stok bilgisini hemen iletelim.</p></li>'
         '</ol></div>\n</div></section>')
h = sub('<section class="wrap rv"><div class="why">', '</section>', neden, h)

# şubeler
a = '<div class="sec-h rv"><h2>İki şube,<br />tek şehir: Kayseri</h2>'
assert h.count(a) == 1
h = h.replace(a, '<div class="sec-h rv"><div><span class="el">yolunuz düşerse, çay hazır</span><h2>Şubelerimiz</h2></div>')
assert h.count('<div class="brs rv">') == 1 and h.count('</div>\n<div class="map rv">') == 1
h = h.replace('<div class="brs rv">', '<div class="bw rv">' + fig('pl4', 'vitrin', 'Şahan Optik mağazasının önü', 'Şehir Hastanesi karşısındayız') + '<div class="brs">')
h = h.replace('</div>\n<div class="map rv">', '</div></div>\n<div class="map rv">')

a = '<span>Kayseri · Şehir Hastanesi karşısı ve Mimsin</span>'
assert h.count(a) == 1
h = h.replace(a, '<div class="tpt" id="tpt"><span class="tpd">Kayseri · Şehir Hastanesi karşısı ve Mimsin</span></div>')
a = '<a class="fab" data-wa=""'
assert h.count(a) == 1
h = h.replace(a, '<a class="fab2" href="/p/yuz-sekli-rehberi.html" aria-label="Yüz şekline göre gözlük seçimi"><span class="fab2-t"><b>Yüzüme hangi gözlük?</b>Yüz şekline göre seçim</span><svg viewBox="-64 -64 128 128" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="-28" cy="0" r="24"/><circle cx="28" cy="0" r="24"/><path d="M-4 -5Q0 -12 4 -5"/><path d="M-52 -8L-61 -15M52 -8L61 -15"/></g></svg></a>' + a)
a = '<div><b>Bize ulaşın</b>'
assert h.count(a) == 1
h = h.replace(a, '<div class="fa"><b>Optik araçlar</b><a href="/p/cam-gosterim-studyosu.html">Cam Gösterim Stüdyosu</a><a href="/p/pd-ve-montaj-yuksekligi-olcer.html">PD ve Montaj Yüksekliği Ölçer</a><a href="/p/gozluk-cami-simulatoru.html">Gözlük Camı Simülatörü</a><a href="/p/optik-araclar.html">Tüm araçlar →</a></div>' + a)
a = '<div class="brands rv" id="brands"></div>'
assert h.count(a) == 1
h = h.replace(a, '<div class="mkg rv" id="brands"></div>')
for need in ['id="hp"', 'id="hpd"', 'id="bnc"', 'id="bnm"', 'id="asb2"', 'id="grid"', 'id="yzt"', 'id="acb2"']:
    assert h.count(need) == 1, need
s = s[:m.start(1)] + json.dumps(h, ensure_ascii=False) + s[m.end(1):]

# haftanın seçimi
rep("<small>Öne çıkan</small><b><span lang=\"en\">'+esc(p.b)+'</span> '+esc(p.m)+'</b></span>",
    "<small>Haftanın seçimi</small><b><span lang=\"en\">'+esc(p.b)+'</span> '+esc(p.m)+'</b><em>'+esc(p.r)+' · '+esc(p.h)+'</em><u>İncele →</u></span>")

EN = {"Kayseri · 2 şube": "Kayseri · 2 branches", "Gözlük seçmek": "Choosing glasses", "sadece": "is more than", "tarz": "style", "meselesi": "alone;", "değildir.": "it is about fit.",
      "Yüzünüze, numaranıza ve gününüze uyanı birlikte buluruz. Acele yok; çayınız da bizden.": "We find what suits your face, your prescription and your day together. No rush; the tea is on us.",
      "Koleksiyona göz atın": "Browse the collection", "mağazadan, hoş geldiniz": "from the shop, welcome", "Kayseri göğü altında": "under the Kayseri sky",
      "çay hazır, buyurun!": "the tea is ready, come in!", "Haftanın seçimi": "Pick of the week", "İncele →": "View →", "beğendiğinizi sorun, hemen dönelim": "ask about the one you like, we reply fast",
      "masadaki her şey ikram": "everything on the table is on us", "Bizde işler": "How we", "böyle": "do things", "yürür": "here",
      "Çay demli, ikram bizden": "The tea is brewed and on us", "Masada gördüğünüz her şey ikramımızdır. Acele etmeden bakın.": "Everything you see on the table is our treat. Take your time.",
      "Önce yüzünüze bakarız": "We look at your face first", "Gözlük seçmek tarz kadar yüz şekli ve ölçü işidir; birlikte deneriz.": "Choosing glasses is as much about face shape and size as style; we try them on together.",
      "Fiyatı tek mesajla söyleriz": "One message gets you the price", "WhatsApp'tan yazın; fiyat ve stok bilgisini hemen iletelim.": "Message us on WhatsApp and we send price and stock right away.",
      "Erciyes'in eteğinde": "At the foot of Mount Erciyes", "Şahan Optik camından": "through a Şahan Optik lens", "bulanık": "blurry", "net": "sharp", "camın içinden bakın": "look through the lens", "Yüzüme hangi gözlük?": "Which frame suits me?", "Yüz şekline göre seçim": "Choose by face shape", "İki şube,": "Two branches,", "Şubelerimiz": "Our branches", "yolunuz düşerse, çay hazır": "drop by, the tea is ready", "tek şehir:": "one city:", "Şehir Hastanesi karşısındayız": "Opposite the City Hospital",
      "Şahan Optik mağazasından bir kare": "A moment from the Şahan Optik shop", "Şahan Optik mağazasının önü": "The Şahan Optik shopfront"}
i = s.index('};window.GO_TK=')
cur = s[s.index('window.GO_EN={'):i]
s = s[:i] + ''.join(',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) for k, v in EN.items() if (json.dumps(k, ensure_ascii=False) + ':') not in cur) + s[i:]
TICK = """<script>//<![CDATA[
(function(){function go(){var t=document.getElementById('tpt'),L=window.GO_BL||[];if(!t||L.length<2)return;var h='';
L.forEach(function(x){var s=document.createElement('span');s.textContent=x.t;h+='<a href="'+x.u+'">'+s.innerHTML+'</a><i></i>'});
t.innerHTML='<b class="tpl">rehberden</b><div class="tpm"><div class="tpr">'+h+h+'</div></div>';
t.querySelector('.tpr').style.animationDuration=Math.max(60,L.length*14)+'s';t.classList.add('on')}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
//]]></script>"""
rep('</body>', TICK + '</body>')
ARAC = """<script>//<![CDATA[
(function(){var R={'/p/optik-araclar.html':['merkez','Optik araçlar'],'/p/pd-ve-montaj-yuksekligi-olcer.html':['olcer','PD ve Montaj Yüksekliği Ölçer'],'/p/gozluk-cami-simulatoru.html':['simulator','Gözlük Camı Simülatörü'],'/p/cam-gosterim-studyosu.html':['studyo','Cam Gösterim Stüdyosu']};
var q=(location.search.match(/[?&]arac=([a-z]+)/)||[])[1],r=R[location.pathname];if(!r&&q)for(var k in R)if(R[k][0]===q)r=R[k];
var fb=document.querySelector('.fab2');
if(!r){if(fb&&!sessionStorage.getItem('fab2')){setTimeout(function(){fb.classList.add('ilk')},2500);setTimeout(function(){fb.classList.remove('ilk')},8500);try{sessionStorage.setItem('fab2','1')}catch(e){}}return}
function go(){var u=document.getElementById('ust');if(!u)return;document.body.classList.add('sp','so-arac-sayfa');var h0=document.querySelector('.hr h1');if(h0)h0.remove();
u.insertAdjacentHTML('afterbegin','<div class="spw sp-arac"><div class="wrap"><nav class="bc" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span>'+(r[0]!=='merkez'?'<a href="/p/optik-araclar.html">Optik araçlar</a><span>/</span>':'')+'<b>'+r[1]+'</b></nav><div class="so-arac" data-arac="'+r[0]+'"></div></div></div>');
document.title=r[1]+' | Şahan Optik Kayseri';var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/gh/cagataygulumser/sahan-optik@ARACSHA/araclar/yukle.js';s.charset='utf-8';document.body.appendChild(s)}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
//]]></script>"""
ARACSHA = open('/home/claude/w2/ARACSHA').read().strip()
rep('</body>', ARAC.replace('ARACSHA', ARACSHA) + '</body>')
NV = """<script>//<![CDATA[
(function(){var el=document.getElementById('nv');if(!el)return;var k=el.querySelector('.nv-k');
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var W=0,H=0,x=0,y=0,tx=0,ty=0,user=0,t0=performance.now();
function size(){var r=k.getBoundingClientRect();W=r.width;H=r.height;var g=W*0.84;k.style.setProperty('--gw',g+'px');k.style.setProperty('--r',(g*23/140)+'px');k.style.setProperty('--d',(g*28/140)+'px');if(!x){x=tx=W*0.62;y=ty=H*0.34}}
size();addEventListener('resize',size);
function mv(e){var r=k.getBoundingClientRect(),p=e.touches?e.touches[0]:e;tx=Math.max(W*.3,Math.min(W*.7,p.clientX-r.left));ty=Math.max(H*.18,Math.min(H*.82,p.clientY-r.top));user=performance.now()}
k.addEventListener('pointermove',mv);k.addEventListener('touchmove',mv,{passive:true});
function f(now){if(!rm&&now-user>2200){var s=(now-t0)/1000;tx=W*(0.5+0.16*Math.sin(s*0.45));ty=H*(0.35+0.05*Math.sin(s*0.9))}
x+=(tx-x)*0.08;y+=(ty-y)*0.08;k.style.setProperty('--x',x+'px');k.style.setProperty('--y',y+'px');
k.style.setProperty('--tilt',((tx-x)*0.06).toFixed(2)+'deg');requestAnimationFrame(f)}
requestAnimationFrame(f)})();
//]]></script>"""
rep('</body>', NV + '</body>')
open(OUT, 'w', encoding='utf8').write(s)
print('özgün yazıldı', len(s))
