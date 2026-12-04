#!/usr/bin/env python3
"""Güneş Optik temasını/içeriğini Şahan Optik'e dönüştürür.
Kullanım: donustur.py KAYNAK_DIZIN HEDEF_DIZIN CDN_SHA"""
import re, sys, json, os

SRC, DST, SHA = sys.argv[1], sys.argv[2], sys.argv[3]

TEL1, TEL1G = '905516885522', '0551 688 55 22'
TEL2, TEL2G = '905515633800', '0551 563 38 00'
ADR1 = 'Şeker Mah., Muhsin Yazıcıoğlu Blv. No:74/F, 38070 Kocasinan / Kayseri'
ADR2 = 'Mimsin, Kayseri'
PID = 'ChIJTZUBOMgRKxURKOkZQl6sFgk'
LAT = '38.7706617,35.4131446'
SAAT_TR = 'Hafta içi 08.30 – 21.00 · Cumartesi 08.30 – 17.00 · Pazar kapalı'
SAAT_EN = 'Weekdays 08:30 – 21:00 · Saturday 08:30 – 17:00 · Closed on Sunday'
DESC = 'Kayseri’de güneş gözlüğü, numaralı gözlük ve kontakt lens. Modelleri inceleyin, Şehir Hastanesi karşısı ve Mimsin şubelerimizde deneyin.'

# --- renkler (büyük/küçük harf duyarsız) ---
HEX = {
 'FBE115':'FF5A1F','FFD000':'E94A12','FBB800':'E94A12','FFF07A':'FF8A5C',
 'FFE65A':'FFC2A8','FFF2A8':'FFDCCB','FFF1A6':'FFDCCB','FFF8D4':'FFECE2','FFFAE0':'FFF1EA','FFF7CC':'FFE9DE',
 'FFFDF2':'FFFAF7','FFFEF8':'FFFAF7','FFFDF5':'FFFFFF','F3EDC9':'F6DDD0','F0EACB':'F6DDD0',
 '141516':'101223','F5F5F2':'F3F4F8','F4F0E4':'F3F4F8','E8E8E3':'DCDEE8','E6E0CF':'DCDEE8','6A675C':'5D6075',
 'EDEDE8':'E9EBF2','D6D6CF':'C9CCDA','3B3A34':'41445A','3B3604':'3A2A22','4A483F':'41445A','4A4A44':'41445A',
 '3D3D38':'41445A','4D4A38':'4A342A','5C5840':'5A3F33','55554E':'565A70','6B6750':'6A4A3C',
 '2C2D2F':'262A47','232425':'1C1F3A','3A3B3D':'30345A','1B1B1B':'101223',
 'C9C7BD':'C5C8DA','C9C9C2':'C5C8DA','BDBDB6':'C5C8DA','8E8C82':'9296B0','9C9C95':'9296B0','8A887C':'8A8EA8',
 '55564F':'565A80','BDBDB4':'B4B8CC',
}
RGBA = {'rgba(20,21,22,':'rgba(16,18,35,','rgba(251,225,21,':'rgba(255,90,31,','rgba(120,95,0,':'rgba(150,50,0,',
        'rgba(90,70,0,':'rgba(120,40,0,','rgba(255,253,245,':'rgba(255,255,255,'}

def renk(s):
    def f(m):
        h = m.group(1).upper()
        return '#' + HEX[h] if h in HEX else m.group(0)
    s = re.sub(r'#([0-9A-Fa-f]{6})\b', f, s)
    for a, b in RGBA.items():
        s = s.replace(a, b)
    return s

# --- ortak metin değişimleri (tema + içe aktarma dosyaları) ---
def metin(s):
    R = [
     # adres ve iletişim
     ('Ortacami, Hükümet Cd. No:56/A, 59000 Süleymanpaşa / Tekirdağ', ADR1),
     ('Ortacami, Hükümet Cd. No:56/A, Süleymanpaşa / Tekirdağ', ADR1),
     (' · destek@gunesoptiklens.com', ''), (' · E-posta: destek@gunesoptiklens.com', ''),
     ('WhatsApp, telefon ya da e-posta ile yazdığınızda', 'WhatsApp ya da telefonla yazdığınızda'),
     ('yukarıdaki adres ya da e-posta üzerinden', 'yukarıdaki adres ya da telefon üzerinden'),
     ('by WhatsApp, phone or e-mail,', 'by WhatsApp or phone,'), ('to the address or e-mail above', 'to the address or phone number above'),
     ('Pazartesi – Cumartesi 08.00 – 19.00 · Pazar kapalı', SAAT_TR),
     ('+90 539 610 59 59', '+90 551 688 55 22'), ('0 539 610 59 59', TEL1G), ('0539 610 59 59', TEL1G),
     ('905396105959', TEL1), ('05396105959', '0' + TEL1[2:]),
     ('gunes-optik.blogspot.com', 'sahanoptik.cagataygulumser.com'),
     ('gunes.optik_tekirdag', 'sahanoptik'),
     # yer adları (ek uyumu)
     ("Tekirdağ Süleymanpaşa'daki", "Kayseri'deki"), ("Tekirdağ Süleymanpaşa&#x27;daki", "Kayseri&#x27;deki"),
     ("Tekirdağ Süleymanpaşa\\'da", "Kayseri\\'de"), ("Tekirdağ Süleymanpaşa'da", "Kayseri'de"),
     ("Tekirdağ Süleymanpaşa&#x27;da", "Kayseri&#x27;de"),
     ("Tekirdağ'daki mağazamızda", "Kayseri'deki şubelerimizde"),
     ("Tekirdağ'daki", "Kayseri'deki"), ("Tekirdağ&#x27;daki", "Kayseri&#x27;deki"),
     ("Tekirdağ'da", "Kayseri'de"), ("Tekirdağ’da", "Kayseri’de"), ("Tekirdağ&#x27;da", "Kayseri&#x27;de"),
     ('in Süleymanpaşa, Tekirdağ', 'in Kayseri'), ('Süleymanpaşa, Tekirdağ', 'Kayseri'),
     ('Süleymanpaşa / Tekirdağ', 'Kocasinan / Kayseri'),
     ('our store in Tekirdağ', 'our branches in Kayseri'),
     ('Tekirdağ', 'Kayseri'),
     ('Güneş Optik', 'Şahan Optik'),
    ]
    for a, b in R:
        s = s.replace(a, b)
    s = re.sub(r'cagataygulumser/gunes-optik@[0-9a-f]+', 'cagataygulumser/sahan-optik@' + SHA, s)
    return s

WA_SVG_PATH = None

def tema(s):
    # 1) başlık / meta
    s = re.sub(r"<meta content='[^']*' name='description'/>", "<meta content='%s' name='description'/>" % DESC, s)
    s = re.sub(r"<meta content='[^']*' property='og:description'/>", "<meta content='%s' property='og:description'/>" % DESC, s)
    # 2) yazı tipleri
    s = s.replace('family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800', 'family=Sora:wght@600;700;800')
    s = s.replace('family=Instrument+Sans:wght@400;500;600', 'family=Manrope:wght@400;500;600;700')
    s = s.replace('"Bricolage Grotesque"', '"Sora"').replace('"Instrument Sans"', '"Manrope"')
    # 3) schema.org
    a = s.index('{"@context": "https://schema.org", "@type": "Optician"'); b = s.index('\n', a)
    ld = {"@context": "https://schema.org", "@type": "Optician", "name": "Şahan Optik", "telephone": "+" + TEL1,
          "image": "https://cdn.jsdelivr.net/gh/cagataygulumser/sahan-optik@%s/brand/og.png" % SHA,
          "address": {"@type": "PostalAddress", "streetAddress": "Şeker Mah., Muhsin Yazıcıoğlu Blv. No:74/F", "postalCode": "38070",
                      "addressLocality": "Kocasinan", "addressRegion": "Kayseri", "addressCountry": "TR"},
          "geo": {"@type": "GeoCoordinates", "latitude": 38.7706617, "longitude": 35.4131446},
          "openingHoursSpecification": [
              {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "21:00"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:30", "closes": "17:00"}],
          "sameAs": ["https://www.instagram.com/sahanoptik"]}
    s = s[:a] + json.dumps(ld, ensure_ascii=False) + s[b:]
    # 4) og görseli
    s = s.replace("brand/logo-ana.png' property='og:image'", "brand/og.png' property='og:image'")

    # 5) uygulama HTML'i (JS dizgisi içinde)
    m = re.search(r'document\.getElementById\("app"\)\.innerHTML=("(?:[^"\\]|\\.)*");', s)
    html = json.loads(m.group(1))
    logo = open(os.path.join(DST, 'brand', 'logo-inline.svg'), encoding='utf8').read().replace('xmlns="http://www.w3.org/2000/svg" ', '').replace('<svg ', '<svg class="lg" ')
    html, n = re.subn(r'<svg class="lg".*?</svg>', lambda _: logo, html, flags=re.S)
    assert n == 2, n
    wa_icon = re.search(r'<a class="btn btn-wa btn-sm" data-wa="" href="#">(<svg.*?</svg>)', html, re.S).group(1)
    # mağaza bölümü
    a = html.index('<section class="wrap rv" id="magaza">'); b = html.index('</section>', a) + len('</section>')
    old = html[a:b]
    ic = dict(
      pin=re.search(r'(<svg[^>]*><path d="M12 22s7.*?</svg>)', old, re.S).group(1),
      tel=re.search(r'<a href="tel:[^"]*">(<svg.*?</svg>)', old, re.S).group(1),
      saat=re.search(r'<div>(<svg.*?</svg>)<span><small>Çalışma saatleri', old, re.S).group(1),
      ig=re.search(r'(<svg[^>]*><rect x="3\.500" y="3\.500".*?</svg>)', old, re.S).group(1))
    def wal(tel):
        return 'https://wa.me/%s?text=Merhaba%%2C%%20bilgi%%20almak%%20istiyorum.' % tel
    maps1 = 'https://www.google.com/maps/place/?q=place_id:' + PID
    maps2 = 'https://www.google.com/maps/search/?api=1&amp;query=%C5%9Eahan+Optik+Mimsin+Kayseri'
    rows = (
      '<div class="sb"><b>Şehir Hastanesi şubesi</b></div>\n'
      '<a href="%s" target="_blank" rel="noopener">%s<span><small>Adres</small>%s</span></a>\n' % (maps1, ic['pin'], ADR1) +
      '<div>%s<span><small>Telefon ve WhatsApp</small><a href="tel:+%s">%s</a><i> · </i><a href="%s" target="_blank" rel="noopener">WhatsApp\'tan yazın</a></span></div>\n' % (ic['tel'], TEL1, TEL1G, wal(TEL1)) +
      '<div>%s<span><small>Çalışma saatleri</small>%s</span></div>\n' % (ic['saat'], SAAT_TR) +
      '<div class="sb"><b>Mimsin şubesi</b></div>\n'
      '<a href="%s" target="_blank" rel="noopener">%s<span><small>Adres</small>%s</span></a>\n' % (maps2, ic['pin'], ADR2) +
      '<div>%s<span><small>Telefon ve WhatsApp</small><a href="tel:+%s">%s</a><i> · </i><a href="%s" target="_blank" rel="noopener">WhatsApp\'tan yazın</a></span></div>\n' % (ic['tel'], TEL2, TEL2G, wal(TEL2)) +
      '<a class="sbi" href="https://www.instagram.com/sahanoptik" target="_blank" rel="noopener">%s<span><small>Instagram</small>@sahanoptik</span></a>\n' % ic['ig'])
    new = ('<section class="wrap rv" id="magaza"><div class="shop">\n<div class="shop-t">\n<h2>Şubelerimize<br />bekleriz.</h2>\n'
      '<p>Kayseri\'de iki şubemiz var: Şehir Hastanesi karşısı ve Mimsin. Uğrayın, gözlükleri yerinde deneyin.</p>\n<div class="rows">\n' + rows + '</div>\n'
      '<div class="gg"><a class="btn btn-s btn-sm" href="%s" target="_blank" rel="noopener">Google yorumlarını okuyun</a>'
      '<a class="btn btn-sm btn-w" href="https://search.google.com/local/writereview?placeid=%s" target="_blank" rel="noopener">Yorum yazın</a></div>\n</div>\n'
      '<div class="map"><iframe title="Şahan Optik harita" loading="lazy" data-emb="Haritayı göster" data-src="https://www.google.com/maps?q=%s&amp;z=17&amp;output=embed"></iframe></div>\n</div></section>' % (maps1, PID, LAT))
    html = html[:a] + new + html[b:]
    # instagram
    codes = ['DgVWXqSIZta', 'DgQZwzpIOop', 'DgIekE3ojtg', 'DfhzaXxo7Ri', 'DfjQgV7o0uz']
    it = iter(codes)
    html, n = re.subn(r'https://www\.instagram\.com/p/[A-Za-z0-9_-]+/embed/', lambda _: 'https://www.instagram.com/p/%s/embed/' % next(it), html)
    assert n == 5, n
    # alt bilgi: e-posta ve Facebook yok, ikinci telefon var
    html, n = re.subn(r'<a href="mailto:[^"]*">[^<]*</a><a href="https://www\.instagram\.com/[^"]*" target="_blank" rel="noopener">Instagram</a><a href="https://www\.facebook\.com/[^"]*" target="_blank" rel="noopener">Facebook</a>',
                      '<a href="tel:+%s">%s</a><a href="https://www.instagram.com/sahanoptik" target="_blank" rel="noopener">Instagram</a>' % (TEL2, TEL2G), html)
    assert n == 1
    html = html.replace('<a href="#magaza">Mağaza ve yol tarifi</a>', '<a href="#magaza">Şubeler ve yol tarifi</a>')
    html = html.replace('</svg>Mağaza</a>', '</svg>Şubeler</a>')
    html = html.replace('© 2026 Güneş Optik · Süleymanpaşa / Tekirdağ', '© 2026 Şahan Optik · Kayseri')
    html = html.replace('Gözlük yüzde belli olur. Mağazaya gelin, aynada görün, öyle karar verin.', 'Gözlük yüzde belli olur. Şubemize gelin, aynada görün, öyle karar verin.')
    s = s[:m.start(1)] + json.dumps(html, ensure_ascii=False) + s[m.end(1):]

    # 6) JS düzeltmeleri
    s = s.replace("function acik(){try{var d=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Istanbul'})),g=d.getDay(),h=d.getHours()+d.getMinutes()/60;return g!==0&&h>=8&&h<19}catch(e){return null}}",
                  "function acik(){try{var d=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Istanbul'})),g=d.getDay(),h=d.getHours()+d.getMinutes()/60;return g!==0&&h>=8.5&&h<(g===6?17:21)}catch(e){return null}}")
    s = s.replace("destination=40.9781895,27.5118652&destination_place_id=ChIJQc_hbIOKtBQRLKLarta9C8E", "destination=%s&destination_place_id=%s" % (LAT, PID))
    s = s.replace("https://www.google.com/maps?q=40.9781895,27.5118652&amp;z=18&amp;output=embed", "https://www.google.com/maps?q=%s&amp;z=17&amp;output=embed" % LAT)
    assert 'ChIJQc' not in s and '40.978' not in s
    # iletişim formu: e-posta düğmesi yok
    s = s.replace("<button class=\"btn btn-l\" type=\"button\" id=\"cfe\">E-postayla gönder</button>", "")
    s = re.sub(r"\n\$\('#cfe'\)\.onclick=function\(\)\{.*?\}\}\n", "}\n", s, count=1, flags=re.S)
    s = s.replace("Mesajınız bize WhatsApp ya da e-posta uygulamanız üzerinden ulaşır; sitede saklanmaz.", "Mesajınız bize WhatsApp üzerinden ulaşır; sitede saklanmaz.")
    s = s.replace("Formu doldurun; mesajınız WhatsApp ya da e-posta uygulamanızda hazır açılsın.", "Formu doldurun; mesajınız WhatsApp uygulamasında hazır açılsın.")
    s = s.replace("<h2>Mağaza bilgileri</h2>", "<h2>Şube bilgileri</h2>")
    s = s.replace("Mağazamız Hükümet Caddesi üzerinde.", "Şehir Hastanesi karşısı ve Mimsin şubelerimizdeyiz.")
    s = s.replace("T('Tekirdağ, Hükümet Caddesi','Tekirdağ, Hükümet Street')", "T('Kayseri, iki şube','Kayseri, two branches')")
    s = s.replace("Tekirdağ Güneş Optik\\'te deneyin", "Kayseri Şahan Optik\\'te deneyin")
    s = s.replace("Hükümet Caddesi üzerinde, Ortacami'deyiz. Uğrayın, gözlükleri yerinde deneyin.", "Kayseri'de iki şubemiz var: Şehir Hastanesi karşısı ve Mimsin. Uğrayın, gözlükleri yerinde deneyin.")
    s = s.replace("We are on Hükümet Street in Ortacami. Drop by and try the glasses on in person.", "We have two branches in Kayseri: opposite the City Hospital and in Mimsin. Drop by and try the glasses on in person.")
    s = s.replace("Our store is on Hükümet Street.", "We are opposite the City Hospital and in Mimsin.")
    s = s.replace("Pazartesi – Cumartesi 08.00 – 19.00 · Pazar kapalı", SAAT_TR).replace("Monday – Saturday 08:00 – 19:00 · Closed on Sunday", SAAT_EN)
    return s

EN_EK = {
 "Şubelerimize": "Visit", "Şehir Hastanesi şubesi": "City Hospital branch", "Mimsin şubesi": "Mimsin branch",
 "Şubeler": "Branches", "Şubeler ve yol tarifi": "Branches and directions", "Şube bilgileri": "Branch details",
 "Mesajınız bize WhatsApp üzerinden ulaşır; sitede saklanmaz.": "Your message reaches us through WhatsApp; it is not stored on the site.",
 "Formu doldurun; mesajınız WhatsApp uygulamasında hazır açılsın.": "Fill in the form and your message opens ready in WhatsApp.",
 "Gözlük yüzde belli olur. Şubemize gelin, aynada görün, öyle karar verin.": "Glasses are best judged on the face. Visit a branch, look in the mirror, then decide.",
 "© 2026 Şahan Optik · Kayseri": "© 2026 Şahan Optik · Kayseri",
 "Mimsin, Kayseri": "Mimsin, Kayseri",
}

CSS_EK = """
/* Şahan Optik: şube satırları, lime etiketler, Sora ayarı */
.rows .sb{border-top:0;padding:22px 0 2px}.rows .sb:first-child{padding-top:0}
.rows .sb b{font:700 21px var(--d);letter-spacing:-.01em;color:var(--sun)}
.rows div a{display:inline;padding:0;border:0;font-size:inherit;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(255,255,255,.35)}
.rows div a:hover{text-decoration-color:currentColor}.rows div i{font-style:normal;opacity:.5}
.spi .rows .sb b{color:var(--sun)}
h1,h2,h3{letter-spacing:-.025em}
.eyebrow{background:#D7F54A;color:#101223;padding:6px 12px;border-radius:99px;font-size:12px}
.eyebrow::before{display:none}
"""

os.makedirs(DST, exist_ok=True)
for f in ['tema.xml', 'yazilar.xml', 'sayfalar.xml', 'rehber.xml']:
    s = open(os.path.join(SRC, f), encoding='utf8').read()
    if f == 'tema.xml':
        s = tema(s)
        s = metin(s)
        s = renk(s)
        # EN sözlüğüne ekler
        i = s.index('};window.GO_TK=')
        s = s[:i] + ''.join(',' + json.dumps(a, ensure_ascii=False) + ':' + json.dumps(b, ensure_ascii=False) for a, b in EN_EK.items()) + s[i:]
        s = s.replace('.gizli{display:none!important}]]></b:skin>', '.gizli{display:none!important}' + CSS_EK + ']]></b:skin>')
    else:
        s = metin(s)
    open(os.path.join(DST, f), 'w', encoding='utf8').write(s)
    left = sorted(set(re.findall(r'[Gg]üneş Optik|gunes[-.]optik|gunesoptik|Tekirda\w*|Süleymanpaşa|Ortacami|Hükümet|0539|facebook|destek@', s)))
    print(f, len(s), 'kalan:', left)
