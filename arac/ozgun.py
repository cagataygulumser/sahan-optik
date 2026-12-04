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
        '<div class="hr-f">' + fig('pl1', 'usta', 'Şahan Optik mağazasından bir kare', 'mağazadan, hoş geldiniz', 660, 825, False)
        + fig('pl2', 'gok', 'Kayseri göğü altında bir güneş gözlüğü', 'Kayseri göğü altında') +
        '<span class="el hr-n">çay hazır, buyurun!</span>' + OK + '</div>\n</div></section>\n\n'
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
      "Erciyes'in eteğinde": "At the foot of Mount Erciyes", "İki şube,": "Two branches,", "Şubelerimiz": "Our branches", "yolunuz düşerse, çay hazır": "drop by, the tea is ready", "tek şehir:": "one city:", "Şehir Hastanesi karşısındayız": "Opposite the City Hospital",
      "Şahan Optik mağazasından bir kare": "A moment from the Şahan Optik shop", "Şahan Optik mağazasının önü": "The Şahan Optik shopfront"}
i = s.index('};window.GO_TK=')
cur = s[s.index('window.GO_EN={'):i]
s = s[:i] + ''.join(',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) for k, v in EN.items() if (json.dumps(k, ensure_ascii=False) + ':') not in cur) + s[i:]
TICK = """<script>//<![CDATA[
(function(){var t=document.getElementById('tpt');if(!t||!window.fetch)return;
fetch('/feeds/posts/summary?alt=json&max-results=10').then(function(r){return r.json()}).then(function(d){
var e=(d.feed&&d.feed.entry)||[];if(e.length<2)return;var h='';
e.forEach(function(x){var u='';(x.link||[]).forEach(function(l){if(l.rel=='alternate')u=l.href});
var s=document.createElement('span');s.textContent=x.title.$t;h+='<a href="'+u+'">'+s.innerHTML+'</a><i></i>'});
t.innerHTML='<b class="tpl">Rehber</b><div class="tpm"><div class="tpr">'+h+h+'</div></div>';
var r=t.querySelector('.tpr');r.style.animationDuration=Math.max(40,e.length*9)+'s';t.classList.add('on')}).catch(function(){})})();
//]]></script>"""
rep('</body>', TICK + '</body>')
open(OUT, 'w', encoding='utf8').write(s)
print('özgün yazıldı', len(s))
