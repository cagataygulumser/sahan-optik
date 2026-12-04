#!/usr/bin/env python3
"""Şahan Optik: Güneş Optik düzeninden bağımsız yeni düzen (2. aşama).
Kullanım: yeni.py GIRIS_TEMA CIKIS_TEMA"""
import re, sys, json

SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf8').read()

# ---------- 1) CSS: köşe yarıçapları + yeni katman ----------
a = s.index('<b:skin><![CDATA[') + len('<b:skin><![CDATA['); b = s.index(']]></b:skin>')
css = s[a:b]
css = css.replace('--r:22px', '--r:8px')
css = re.sub(r'border-radius:(\d+)px (\d+)px 0 0', 'border-radius:8px 8px 0 0', css)
css = re.sub(r'border-radius:(\d+)px 0 0 (\d+)px', 'border-radius:8px 0 0 8px', css)
css = re.sub(r'border-radius:(\d+)px(?=[;}])', lambda m: 'border-radius:8px' if int(m.group(1)) >= 9 else m.group(0), css)
css += open(sys.argv[0].replace('yeni.py', 'yeni.css'), encoding='utf8').read()
s = s[:a] + css + s[b:]

# ---------- 2) Uygulama HTML'i ----------
m = re.search(r'document\.getElementById\("app"\)\.innerHTML=("(?:[^"\\]|\\.)*");', s)
old = json.loads(m.group(1))

def cut(start, end, src=old, inc=True):
    i = src.index(start); j = src.index(end, i) + (len(end) if inc else 0)
    return src[i:j]

LOGO = open(sys.argv[0].replace('yeni.py', 'logo-inline.svg'), encoding='utf8').read()
old = re.sub(r'<svg class="lg".*?</svg>', lambda _: LOGO, old, flags=re.S)
header = cut('<header class="hd"', '</header>')
header = re.sub(r'<a href="#hizmetler">.*?</a>', '', header, flags=re.S)
mm = cut('<div class="mm"', "WhatsApp'tan yazın</a></div>")
mm = re.sub(r'<a class="l" href="#hizmetler">.*?</a>', '', mm, flags=re.S)
lens = cut('<section class="sec" id="lens"', '</section>').replace('<section class="sec" id="lens" style="padding-top:0">', '<section class="sec lz" id="lens">')
why = cut('<section class="wrap rv"><div class="why">', '</section>')
markalar = cut('<section class="sec" id="markalar"', '</section>').replace(' style="padding-top:0"', '')
rehber = cut('<section class="sec" id="rehber"', '</section>')
rehber = re.sub(r'<a class="yzb rv".*?</a>\n', '', rehber, flags=re.S)
insta = cut('<section class="sec" id="instagram"', '</section>')
footer = cut('<footer class="ft"', '</footer>').replace('<a href="#seriler">Seriler</a>', '').replace('<a href="#hizmetler">Hizmetler</a>', '')
tail = old[old.index('<a class="fab"'):]
catb = cut('<div class="catb">', '</select></div>')
rows_old = cut('<div class="rows">', '</div>\n<div class="gg">')
ic_pin = re.search(r'(<svg[^>]*><path d="M12 22s7.*?</svg>)', rows_old, re.S).group(1)
ic_tel = re.search(r'<div>(<svg.*?</svg>)<span><small>Telefon', rows_old, re.S).group(1)
_k = rows_old.index('<small>Çalışma saatleri'); _a = rows_old.rindex('<svg', 0, _k); ic_saat = rows_old[_a:rows_old.index('</svg>', _a) + 6]
wa_ic = re.search(r'<a class="btn btn-wa btn-sm" data-wa="" href="#">(<svg.*?</svg>)', old, re.S).group(1)

PID = 'ChIJTZUBOMgRKxURKOkZQl6sFgk'; LAT = '38.7706617,35.4131446'
MAPS1 = 'https://www.google.com/maps/place/?q=place_id:' + PID
DIR1 = 'https://www.google.com/maps/dir/?api=1&amp;destination=%s&amp;destination_place_id=%s' % (LAT, PID)
MAPS2 = 'https://www.google.com/maps/search/?api=1&amp;query=%C5%9Eahan+Optik+Mimsin+Kayseri'
def wal(t): return 'https://wa.me/%s?text=Merhaba%%2C%%20bilgi%%20almak%%20istiyorum.' % t

def face(d):
    return '<svg viewBox="0 0 38 46" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % d
FACES = [('oval', 'Oval', 'M19 3c8 0 13 7 13 19s-5 21-13 21S6 34 6 22 11 3 19 3Z'),
         ('yuvarlak', 'Yuvarlak', 'M19 5c9 0 15 7 15 18S28 41 19 41 4 34 4 23 10 5 19 5Z'),
         ('kare', 'Kare', 'M8 6h22c2 0 3 1 3 3v19c0 7-6 13-14 13S5 35 5 28V9c0-2 1-3 3-3Z'),
         ('kalp', 'Kalp', 'M19 4c10 0 15 6 15 14 0 10-8 18-15 24C12 36 4 28 4 18 4 10 9 4 19 4Z')]

def sube(rozet_id, rozet, ad, adres_url, adres, tel, telg, saat, dir_url):
    r = ('<div class="br"><span class="brb"%s>%s</span>\n<div class="rows">\n<div class="sb"><b>%s</b></div>\n' % (rozet_id, rozet, ad) +
         '<a href="%s" target="_blank" rel="noopener">%s<span><small>Adres</small>%s</span></a>\n' % (adres_url, ic_pin, adres) +
         '<div>%s<span><small>Telefon ve WhatsApp</small><a href="tel:+%s">%s</a><i> · </i><a href="%s" target="_blank" rel="noopener">WhatsApp\'tan yazın</a></span></div>\n' % (ic_tel, tel, telg, wal(tel)))
    if saat:
        r += '<div>%s<span><small>Çalışma saatleri</small>%s</span></div>\n' % (ic_saat, saat)
    r += ('</div>\n<div class="bra"><a class="btn btn-s btn-sm" href="%s" target="_blank" rel="noopener">%sWhatsApp\'tan yazın</a>' % (wal(tel), wa_ic) +
          '<a class="btn btn-l btn-sm" href="%s" target="_blank" rel="noopener">Yol tarifi alın</a></div></div>\n' % dir_url)
    return r

new_main = '''<main id="ust">
<section class="hr"><div class="hr-t">
<h1><span class="sr">Şahan Optik · Kayseri güneş gözlüğü, numaralı gözlük ve kontakt lens. </span>Doğru çerçeve,<br /><em>net görüş.</em></h1>
<div class="hr-b"><p>Güneş gözlüğü, numaralı gözlük ve kontakt lens. Modeli sitede seçin, şubede deneyin.</p>
<div class="hr-c"><a class="btn btn-s" href="#koleksiyon">Koleksiyonu açın</a><button class="btn btn-w" id="asb2">Bana uygun olanı bul</button></div>
<p class="hr-s"><b id="bnc"></b><span>model</span><i></i><b id="bnm"></b><span>marka</span><i></i><b>2</b><span>şube</span></p></div>
</div><div class="hr-p"><span class="hr-k" aria-hidden="true">Yeni<br />sezon</span><button id="hp"></button><div class="hpd" id="hpd"></div></div></section>

<section class="mq" id="mq" aria-label="Markalar"></section>

<section class="wrap kbs rv" id="hizmetler"><h2 class="sr">Hizmetler</h2>
<a class="kb kb1" href="#koleksiyon"><img class="kbi" loading="lazy" src="https://images.unsplash.com/photo-1519536884455-1a7a58a25322?auto=format&amp;fit=crop&amp;w=900&amp;q=70" alt="" /><i>01</i><span><b>Güneş gözlüğü</b><em>Şekle, markaya ve ölçüye göre filtreleyin →</em></span></a>
<a class="kb kb2" data-msg="Merhaba, numaralı gözlük için bilgi almak istiyorum." href="#"><img class="kbi" loading="lazy" src="https://images.unsplash.com/photo-1534078477103-9f6a18b3a5e2?auto=format&amp;fit=crop&amp;w=900&amp;q=70" alt="" /><i>02</i><span><b>Numaralı gözlük</b><em>Reçetenizi getirin, camınızı birlikte seçelim →</em></span></a>
<a class="kb kb3" href="#lens"><i>03</i><span><b>Kontakt lens</b><em>Kullandığınız lensi bulun, WhatsApp'tan danışın →</em></span></a>
</section>

<section class="sec" id="koleksiyon"><div class="wrap">
<div class="sec-h rv"><h2>Koleksiyon</h2><p>Sitede fiyat yok. Beğendiğiniz modele dokunun, fiyatını ve stok durumunu WhatsApp'tan tek mesajla öğrenin.</p></div>
<div class="ser" id="ser"></div>
<div class="cat">
<aside class="flt" id="flt" aria-label="Filtreler"></aside>
<div class="catm">
''' + catb + '''
<p class="count"><span id="count"></span><button id="shx" hidden>Filtreleri temizle ✕</button></p>
<div class="grid" id="grid"></div>
</div></div>
</div></section>

<section class="wrap rv" id="yuz"><div class="yb">
<div class="yb-t"><small>30 saniyede</small><h2>Yüz şeklinize göre gözlüğünüzü bulun</h2><a class="lk" href="/p/yuz-sekli-rehberi.html">Rehberin tamamı →</a></div>
<div class="yb-o" id="yzt">''' + ''.join('<button data-y="%s">%s<b>%s</b></button>' % (k, face(d), t) for k, t, d in FACES) + '''<button data-y=""><span class="q" aria-hidden="true">?</span><b>Emin değilim</b></button></div>
</div></section>

''' + lens + '\n\n' + why + '\n\n' + markalar + '\n\n' + rehber + '\n\n' + insta + '''

<section class="sec" id="magaza"><div class="wrap">
<div class="sec-h rv"><h2>İki şube,<br />tek şehir: Kayseri</h2><p>Uğrayın, gözlükleri yerinde deneyin.</p></div>
<div class="brs rv">
''' + sube(' id="acb2"', 'Şehir Hastanesi karşısı', 'Şehir Hastanesi şubesi', MAPS1, 'Şeker Mah., Muhsin Yazıcıoğlu Blv. No:74/F, 38070 Kocasinan / Kayseri', '905516885522', '0551 688 55 22', 'Hafta içi 08.30 – 21.00 · Cumartesi 08.30 – 17.00 · Pazar kapalı', DIR1) + sube('', '2. şube', 'Mimsin şubesi', MAPS2, 'Mimsin, Kayseri', '905515633800', '0551 563 38 00', 'Hafta içi 08.30 – 21.00 · Cumartesi 08.30 – 17.00 · Pazar kapalı', MAPS2) + '''</div>
<div class="map rv"><iframe title="Şahan Optik harita" loading="lazy" data-emb="Haritayı göster" data-src="https://www.google.com/maps?q=''' + LAT + '''&amp;z=17&amp;output=embed"></iframe></div>
<div class="gg"><a class="btn btn-k btn-sm" href="''' + MAPS1 + '''" target="_blank" rel="noopener">Google yorumlarını okuyun</a><a class="btn btn-l btn-sm" href="https://search.google.com/local/writereview?placeid=''' + PID + '''" target="_blank" rel="noopener">Yorum yazın</a><a class="btn btn-l btn-sm" href="https://www.instagram.com/sahanoptik" target="_blank" rel="noopener">@sahanoptik</a></div>
</div></section>
</main>
'''
strip = '<div class="tp"><div class="wrap"><span>Kayseri · Şehir Hastanesi karşısı ve Mimsin</span><span class="tpa" id="acb"></span><span id="ay" hidden></span></div></div>\n'
new = strip + header + '\n\n' + mm + '\n\n' + new_main + '\n' + footer + '\n\n' + tail
for need in ['id="hd"', 'id="logo"', 'id="srb"', 'id="lng"', 'id="favb"', 'id="favn"', 'id="burger"', 'id="mm"', 'id="mmx"', 'id="ay"', 'id="bnc"', 'id="bnm"',
             'id="ser"', 'id="flt"', 'id="fltb"', 'id="asb"', 'id="olb"', 'id="q"', 'id="srt"', 'id="count"', 'id="shx"', 'id="grid"', 'id="ltab"', 'id="lsub"',
             'id="lgrid"', 'id="lmore"', 'id="brands"', 'id="rehb"', 'id="ov"', 'id="ov2"', 'id="ck"', 'id="toast"', 'id="pwa"']:
    assert new.count(need) == 1, need
s = s[:m.start(1)] + json.dumps(new, ensure_ascii=False) + s[m.end(1):]

# ---------- 3) JS ----------
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

# öne çıkan model (bento yerine)
i = s.index("var feat=['persol-po3350s'"); j = s.index("if(t)open(t.dataset.s)};", i) + len("if(t)open(t.dataset.s)};")
s = s[:i] + r"""var feat=['persol-po3350s','prada-pr13ys','burberry-be4308','miu-miu-mu-a55s'].map(by).filter(Boolean);if(!feat.length)feat=P.slice(0,4);
var hp=$('#hp'),hpd=$('#hpd'),hi=0,ht=0;
function hset(i){hi=(i+feat.length)%feat.length;var p=feat[hi];hp.dataset.s=p.s;hp.setAttribute('aria-label',p.b+' '+p.m);hp.innerHTML='<img width="1600" height="1000" fetchpriority="high" src="'+IMG+p.s+'-1.webp" alt="'+esc(p.b+' '+p.m)+' güneş gözlüğü"><span class="hpc"><small>Öne çıkan</small><b><span lang="en">'+esc(p.b)+'</span> '+esc(p.m)+'</b></span>';$$('#hpd button').forEach(function(d,k){d.classList.toggle('on',k===hi)})}
hpd.innerHTML=feat.map(function(p){return '<button aria-label="'+esc(p.b+' '+p.m)+'"></button>'}).join('');hset(0);
hp.onclick=function(){open(hp.dataset.s)};
hpd.onclick=function(e){var b=e.target.closest('button');if(b){clearInterval(ht);hset($$('#hpd button').indexOf(b))}};
if(feat.length>1&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches))ht=setInterval(function(){hset(hi+1)},5000);""" + s[j:]

# filtreler: açılır gruplar
i = s.index("function fdraw(base){"); j = s.index("\nfunction draw(){", i)
s = s[:i] + r"""function fdraw(base){var op=$$('#flt details[open]').map(function(d){return d.dataset.k});$('#flt').innerHTML='<div class="flh"><b>Filtrele</b><button id="fclr">Temizle</button><button id="fcls" aria-label="Kapat">✕</button></div>'+FG.map(function(f){var vals=[];P.forEach(function(p){f[2](p).forEach(function(v){if(vals.indexOf(v)<0)vals.push(v)})});
if(f[0]==='w')vals=WB.map(function(x){return x[0]}).filter(function(v){return vals.indexOf(v)>-1});else vals.sort(function(a,b){return a.localeCompare(b,'tr')});var c=st[f[0]].length;
return '<details class="fd" data-k="'+f[0]+'"'+(op.indexOf(f[0])>-1?' open':'')+'><summary><span>'+f[1]+'</span>'+(c?'<em>'+c+'</em>':'')+'</summary><div class="fdp">'+vals.map(function(v){var n=base.filter(function(p){return pass(p,f[0])&&f[2](p).indexOf(v)>-1}).length;return '<label class="'+(n?'':'z')+'"><input type="checkbox" data-k="'+f[0]+'" value="'+esc(v)+'"'+(st[f[0]].indexOf(v)>-1?' checked':'')+'><span>'+esc(v)+'</span><i>'+n+'</i></label>'}).join('')+'</div></details>'}).join('')+'<button class="btn btn-k flok" id="flok">Sonuçları göster</button>'}
document.addEventListener('click',function(e){if(!e.target.isConnected)return;$$('#flt details[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})});""" + s[j:]

# marka şeridi
rep("$('#brands').onclick=function(e){var b=e.target.closest('button');if(b)pick(b.dataset.b)};",
    "$('#brands').onclick=function(e){var b=e.target.closest('button');if(b)pick(b.dataset.b)};\n"
    "(function(){var mq=$('#mq');if(!mq)return;function half(h){return names.map(function(n){return '<button data-b=\"'+esc(n)+'\" lang=\"en\"'+(h?' tabindex=\"-1\"':'')+'>'+esc(n)+'</button><i></i>'}).join('')}"
    "mq.innerHTML='<div class=\"mqt\">'+half(0)+'<span aria-hidden=\"true\" style=\"display:contents\">'+half(1)+'</span></div>';mq.onclick=function(e){var b=e.target.closest('button');if(b)pick(b.dataset.b)}})();")

# yüz şekli kutuları + ikinci asistan düğmesi
rep("$('#asb').onclick=function(){qi=0;A={};ask()};",
    "$('#asb').onclick=function(){qi=0;A={};ask()};\n"
    "(function(){var a2=$('#asb2');if(a2)a2.onclick=function(){qi=0;A={};ask()};var yt=$('#yzt');if(yt)yt.onclick=function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.y)setF({h:FIT[b.dataset.y].slice()});else{qi=0;A={};ask()}}})();")

# açık/kapalı rozetleri
i = s.index("function pageFull(slug){")
s = s[:i] + "(function(){var o=acik();['#acb','#acb2'].forEach(function(q,k){var b=$(q);if(!b)return;if(o===null){if(!k)b.textContent='Hafta içi 08.30 – 21.00';return}b.textContent=o?'Şu an açığız':'Şu an kapalıyız';b.classList.toggle('on',o)})})();\n" + s[i:]

# iletişim sayfası iki şubenin satırlarını da alsın
rep("$('#magaza .rows').innerHTML", "$$('#magaza .rows').map(function(r){return r.innerHTML}).join('')")
rep("$('.mh h1')", "$('.hr h1')", 3)

BF = ['1561301028-afb489ade36a', '1544715008-3e80206edd9e', '1590412732351-8afb84aa0dd4', '1582142366243-0b6a4aca0d99', '1514908194807-7c111c343975', '1486250944723-86bca2b15b06']
rep("function bcov(b){", "var BF=" + json.dumps(['https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=900&q=70' % x for x in BF]) + ";function bcov(b){var f=BF[BL.indexOf(b)];if(f)return '<span class=\"svi f\"><img loading=\"lazy\" src=\"'+f+'\" alt=\"\"></span>';")

# EN ekleri
EN = {"Doğru çerçeve,": "The right frame,", "net görüş.": "clear vision.",
      "Şahan Optik · Kayseri güneş gözlüğü, numaralı gözlük ve kontakt lens.": "Şahan Optik · Sunglasses, prescription glasses and contact lenses in Kayseri.",
      "Güneş gözlüğü, numaralı gözlük ve kontakt lens. Modeli sitede seçin, şubede deneyin.": "Sunglasses, prescription glasses and contact lenses. Pick a model on the site, try it on at a branch.",
      "Koleksiyonu açın": "Open the collection", "Bana uygun olanı bul": "Find what suits me", "şube": "branches", "Yeni": "New", "sezon": "season",
      "Öne çıkan": "Featured", "Hizmetler": "Services", "Koleksiyon": "Collection",
      "Şekle, markaya ve ölçüye göre filtreleyin →": "Filter by shape, brand and size →",
      "Reçetenizi getirin, camınızı birlikte seçelim →": "Bring your prescription and we choose your lenses together →",
      "Kullandığınız lensi bulun, WhatsApp'tan danışın →": "Find your lenses and ask us on WhatsApp →",
      "30 saniyede": "In 30 seconds", "Yüz şeklinize göre gözlüğünüzü bulun": "Find your glasses by face shape", "Rehberin tamamı →": "Full guide →",
      "Emin değilim": "Not sure", "İki şube,": "Two branches,", "tek şehir: Kayseri": "one city: Kayseri", "Uğrayın, gözlükleri yerinde deneyin.": "Drop by and try the glasses on in person.",
      "Şehir Hastanesi karşısı": "Opposite the City Hospital", "2. şube": "2nd branch", "Kayseri · Şehir Hastanesi karşısı ve Mimsin": "Kayseri · Opposite the City Hospital and in Mimsin",
      "Hafta içi 08.30 – 21.00": "Weekdays 08:30 – 21:00", "Yol tarifi alın": "Get directions", "Kalp": "Heart", "@sahanoptik": "@sahanoptik"}
i = s.index('};window.GO_TK=')
cur = s[s.index('window.GO_EN={'):i]
s = s[:i] + ''.join(',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) for k, v in EN.items() if (json.dumps(k, ensure_ascii=False) + ':') not in cur) + s[i:]

open(OUT, 'w', encoding='utf8').write(s)
print('yazıldı', len(s))
