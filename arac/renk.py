#!/usr/bin/env python3
"""Şahan Optik 4. aşama: siyah-beyaz-kırmızı palet. Kullanım: renk.py TEMA"""
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf8').read()
HEX = {
 # turuncu → kırmızı
 'FF5A1F': 'D7192A', 'E94A12': 'B0121F', 'C93A00': 'A8101E', 'FF7A2F': 'E0404F',
 'FF8A5C': 'E85A66', 'FFC2A8': 'F5B8BE', 'FFDCCB': 'F9D6D9', 'FFECE2': 'FCEDEE', 'FFF1EA': 'FCEFF0',
 'FFFAF7': 'FFFAFA', 'F6DDD0': 'F2D4D7', 'FFE9DE': 'FBE7E9',
 '3A2A22': '2A2A2A', '4A342A': '3A3A3A', '5A3F33': '444444', '6A4A3C': '4E4E4E',
 # lime → açık kırmızı zemin
 'D7F54A': 'FCEDEE',
 # lacivert → siyah ve griler
 '101223': '111111', '1C1F3A': '1E1E1E', '262A47': '2A2A2A', '30345A': '333333', '41445A': '3E3E3E',
 '565A70': '575757', '5D6075': '5E5E5E', '565A80': '5A5A5A', '8A8EA8': '8C8C8C', '9296B0': '949494',
 'A9ADC4': 'A6A6A6', 'B4B8CC': 'B5B5B5', 'C5C8DA': 'C8C8C8', 'C9CCDA': 'CACACA', 'DCDEE8': 'E4E4E4',
 'E9EBF2': 'ECECEC', 'F3F4F8': 'F4F4F4', '17964C': '17964C',
}
def f(m):
    h = m.group(1).upper()
    return '#' + HEX[h] if h in HEX else m.group(0)
s = re.sub(r'#([0-9A-Fa-f]{6})\b', f, s)
for a, b in {'rgba(255,90,31,': 'rgba(215,25,42,', 'rgba(16,18,35,': 'rgba(17,17,17,',
             'rgba(150,50,0,': 'rgba(120,10,20,', 'rgba(120,40,0,': 'rgba(120,10,20,'}.items():
    s = s.replace(a, b)
CSS = """
/* siyah-beyaz-kırmızı: kırmızı zeminde beyaz yazı */
.btn-s,.btn-s:hover,.go i,.card:hover .go i,.fd summary em,.favb i,.ltab button.on i,.bd span.du,.yb-o button:hover{color:#fff}
.btn-k:hover,.hd .btn-wa:hover{background:var(--sun);color:#fff}
.brands button:hover,.brands button:focus-visible,.brands button.plain:hover,.brands button:hover small,.brands button:focus-visible small,.brands button.plain:hover small{color:#fff}
.card:hover .go i{background:var(--ink)}
.eyebrow,.bd span{color:var(--sun2)}
.bd span.du{background:var(--ink)}
"""
a = s.index(']]></b:skin>')
s = s[:a] + CSS + s[a:]
# pembe yok: kırmızının açık tonları griye
for a_, b_ in [('#FCEDEE','#F4F4F4'),('#FCEFF0','#F4F4F4'),('#FBE7E9','#F4F4F4'),('#F9D6D9','#EAEAEA'),('#F5B8BE','#D6D6D6'),('#E0404F','#D7192A'),('#F2D4D7','#E4E4E4')]:
    s = re.sub(re.escape(a_), b_, s, flags=re.I)
left = sorted(set(m.upper() for m in re.findall(r'#(FF5A1F|101223|D7F54A|E94A12)\b', s, re.I)))
open(p, 'w', encoding='utf8').write(s)
print('renk:', len(s), 'kalan eski renk:', left)
