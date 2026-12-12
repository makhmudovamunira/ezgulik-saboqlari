import sys, json, html
sys.path.insert(0, '/tmp/book')
import content as C
from orn import *

B = C.fix(C.BOOK); INTRO = C.fix(C.INTRO); HOWTO = C.fix(C.HOWTO); BOXES = C.fix(C.BOXES)
VALUES = C.fix(C.VALUES); SKILLS = C.fix(C.SKILLS); L = C.fix(C.LESSONS); GL = C.fix(C.GLOSSARY); CREDIT = C.fix(C.CREDIT)
T = C.typo
e = html.escape
PAGES = json.loads(open(sys.argv[2]).read()) if len(sys.argv) > 2 else {}
ACC = [LAPIS, TURQ, POM, "#A8761C"]

css = open('/tmp/book/fonts/fonts.css').read()
css += f"""
@page {{ size: A4; margin: 20mm 18mm 22mm 18mm;
  @bottom-center {{ content: counter(page); font: 600 9pt Manrope; color: {LAPIS}; }}
  @bottom-left {{ content: "{T('Ezgulik saboqlari')}"; font: 400 8pt Manrope; color: #8a93a6; }} }}
@page cover {{ margin: 0; @bottom-center {{ content: none }} @bottom-left {{ content: none }} }}
@page plain {{ @bottom-center {{ content: none }} @bottom-left {{ content: none }} }}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; font: 10pt/1.5 Manrope, sans-serif; color: {INK}; }}
h1, h2, h3, .ph {{ font-family: Philosopher, serif; font-weight: 700; line-height: 1.1; margin: 0; }}
.cover {{ page: cover; width: 210mm; height: 297mm; position: relative; overflow: hidden; background: {LAPIS}; color: #fff; break-after: page; }}
.cover svg.bg {{ position: absolute; inset: 0; }}
.cover .inner {{ position: absolute; left: 20mm; right: 20mm; top: 150mm; }}
.cover .k {{ font: 600 11pt Manrope; color: {GOLD}; letter-spacing: .02em; }}
.cover h1 {{ font-size: 54pt; margin: 4mm 0 5mm; }}
.cover .sub {{ font: 500 15pt/1.35 Manrope; max-width: 140mm; }}
.cover .aud {{ margin-top: 10mm; display: inline-block; background: {GOLD}; color: {INK}; font: 700 10.5pt Manrope; padding: 3mm 6mm; border-radius: 30mm; }}
.cover .foot {{ position: absolute; bottom: 0; left: 0; right: 0; }}
.pg {{ break-before: page; }}
.plain {{ page: plain; }}
h2.sec {{ font-size: 28pt; color: {LAPIS}; margin-bottom: 6mm; }}
h3 {{ font-size: 15pt; color: {LAPIS}; margin: 7mm 0 2.5mm; }}
p {{ margin: 0 0 3mm; }}
.lead {{ font-size: 12pt; }}
.toc td {{ padding: 2.6mm 0; border-bottom: 1px solid #e3e7ef; vertical-align: top; }}
.toc {{ width: 100%; border-collapse: collapse; }}
.toc .n {{ width: 14mm; }} .toc .p {{ text-align: right; width: 14mm; font-weight: 700; color: {LAPIS}; }}
.toc .t {{ font: 700 12pt Philosopher; }} .toc .s {{ font-size: 9pt; color: #5b6478; }}
.toc .ag {{ font-size: 8.5pt; color: #5b6478; width: 22mm; }}
.dot {{ display:inline-block; width: 9mm; height: 9mm; border-radius: 50%; color: #fff; font: 700 11pt/9mm Philosopher; text-align: center; }}
.stages {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; margin: 4mm 0 6mm; }}
.stage {{ border-radius: 4mm; padding: 4mm; color: #fff; }}
.stage b {{ font: 700 14pt Philosopher; display: block; margin-bottom: 1.5mm; }}
.boxes {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }}
.bx {{ border-radius: 3mm; padding: 4mm 5mm; border-left: 0; }}
.bx b {{ font: 700 12pt Philosopher; display: block; margin-bottom: 1mm; }}
.vgrid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.5mm 6mm; font-size: 9pt; line-height: 1.45; }}
.vgrid div b {{ color: {LAPIS}; }}
.matrix {{ width: 100%; border-collapse: collapse; font-size: 8pt; margin-top: 3mm; }}
.matrix th, .matrix td {{ border: 1px solid #dfe4ee; padding: .9mm 1mm; text-align: center; }}
.matrix th.l, .matrix td.l {{ text-align: left; }}
.matrix th.v {{ writing-mode: vertical-rl; transform: rotate(180deg); height: 22mm; font-weight: 600; }}
#map h3 {{ margin: 4mm 0 2mm; }} #map h2.sec {{ margin-bottom: 3mm; }}
.matrix .y {{ color: {POM}; font-size: 11pt; }}
/* dars */
.lhead {{ margin: 0 0 6mm; padding: 7mm 8mm; border-radius: 5mm; color: #fff; position: relative; overflow: hidden; }}
svg.pat {{ position: absolute; inset: 0; }}
.lhead .row {{ position: relative; display: flex; gap: 7mm; align-items: center; }}
.lhead .th {{ font: 600 10pt Manrope; opacity: .9; }}
.lhead h2 {{ font-size: 32pt; margin: 1.5mm 0 0; }}
.meta {{ display: grid; grid-template-columns: 58mm 1fr; gap: 7mm; align-items: start; }}
.side {{ border-radius: 4mm; padding: 5mm; font-size: 9.5pt; }}
.side .m {{ margin-bottom: 3.5mm; }}
.side .m span {{ display: block; font-weight: 700; font-size: 8.5pt; opacity: .75; }}
.chip {{ display: inline-block; padding: .6mm 2.6mm; border-radius: 3mm; margin: .8mm .8mm 0 0; font-size: 8.5pt; font-weight: 600; }}
.kq {{ font: 700 14pt/1.3 Philosopher; margin-bottom: 4mm; }}
ul {{ margin: 0 0 3mm; padding-left: 5mm; }} li {{ margin-bottom: 1.4mm; }}
.prov {{ margin-top: 4mm; border-radius: 4mm; padding: 4mm 5mm; color: #fff; position: relative; overflow: hidden; }}
.prov .q {{ font: 700 15pt Philosopher; }} .prov small {{ display:block; margin-top: 1mm; font-size: 9pt; opacity: .9; }}
.st {{ margin-top: 6mm; }}
.st .hd {{ display: flex; align-items: baseline; gap: 3mm; border-bottom: 2px solid; padding-bottom: 1.5mm; margin-bottom: 3mm; break-after: avoid; }}
.st .hd h3 {{ margin: 0; font-size: 17pt; }}
.st .hd span {{ font-weight: 700; font-size: 9pt; margin-left: auto; }}
ol.steps {{ list-style: none; counter-reset: s; padding: 0; margin: 0; }}
ol.steps li {{ counter-increment: s; position: relative; padding-left: 10mm; margin-bottom: 2.6mm; break-inside: avoid; }}
ol.steps li::before {{ content: counter(s); position: absolute; left: 0; top: .2mm; width: 6.5mm; height: 6.5mm; border-radius: 50%; color: #fff; font: 700 9pt/6.5mm Manrope; text-align: center; background: var(--a); }}
.card {{ border-radius: 4mm; padding: 3.5mm 5mm; margin-top: 4mm; break-inside: avoid; }}
.card h4 {{ font: 700 13pt Philosopher; margin: 0 0 2mm; display: flex; align-items: center; gap: 2.5mm; }}
.card h4 i {{ width: 5mm; height: 5mm; display: inline-block; }}
.story {{ border: 1.5px solid; border-radius: 4mm; padding: 5mm 6mm; margin-top: 5mm; break-inside: avoid; position: relative; }}
.story h4 {{ font: 700 14pt Philosopher; margin: 0 0 2.5mm; }}
.gl dt {{ font: 700 12pt Philosopher; color: {LAPIS}; margin-top: 3mm; }} .gl dd {{ margin: .5mm 0 0; }}
.obs {{ width: 100%; border-collapse: collapse; font-size: 9pt; }}
.obs th, .obs td {{ border: 1px solid #cfd6e4; padding: 2.4mm; text-align: left; }}
.obs th {{ background: #eef2fa; }}
.back {{ page: cover; width: 210mm; height: 297mm; position: relative; overflow: hidden; background: {TURQ}; color: #fff; break-before: page; }}
"""


def tint(c, a):  # hex -> rgba
    c = c.lstrip('#'); r, g, b = int(c[:2], 16), int(c[2:4], 16), int(c[4:], 16)
    return f"rgba({r},{g},{b},{a})"


def icon(kind, col):
    if kind == 'tip':
        return f'<svg viewBox="0 0 20 20"><polygon points="{star8(10,10,9.5)}" fill="{col}"/></svg>'
    if kind == 'fam':
        return f'<svg viewBox="0 0 20 20"><path d="M10 2 18 9v9H2V9z" fill="{col}"/><rect x="8" y="12" width="4" height="6" fill="#fff"/></svg>'
    return f'<svg viewBox="0 0 20 20"><circle cx="10" cy="10" r="9" fill="{col}"/><path d="M10 5v10M5 10h10" stroke="#fff" stroke-width="2.4"/></svg>'


def pat_svg(pid, col, op):
    return f'<svg class="pat" width="100%" height="100%"><defs>{girih_pattern(pid, col, 1.1, 70, op)}</defs><rect width="100%" height="100%" fill="url(#{pid})"/></svg>'


h = [f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>{e(B["title"])}</title><style>{css}</style></head><body>']

# ---------- Muqova
h.append(f'''<section class="cover"><svg class="bg" viewBox="0 0 210 297" preserveAspectRatio="xMidYMid slice" width="100%" height="100%">
<defs>{girih_pattern("cg", "#2f60b8", 0.5, 26, 1)}</defs>
<rect width="210" height="297" fill="url(#cg)"/>
<rect x="0" y="128" width="210" height="169" fill="{LAPIS}"/>
{rosette(150, 70, 52, GOLD, TURQ, POM, LAPIS)}
{rosette(38, 108, 20, GOLD, "#fff", POM, LAPIS)}
</svg>
<div class="inner"><div class="k">{e(B["audience"])}</div><h1>{e(B["title"])}</h1>
<div class="sub">{e(B["subtitle"])}</div><div class="aud">{T("10 ta dars · O'yin, hikoya va muloqot orqali tarbiya")}</div></div>
<div class="foot">{band(840, 46, GOLD, POM, TURQ, "#0f2f6e")}</div></section>''')

# ---------- Titul
h.append(f'''<section class="plain"><div style="height:60mm"></div>
<div style="text-align:center">{medallion("✦", 70)}<h2 class="sec" style="margin-top:6mm">{e(B["title"])}</h2>
<p class="lead">{e(B["subtitle"])}</p><p>{e(B["audience"])}</p></div>
<div style="margin-top:70mm;font-size:8.5pt;color:#5b6478"><p><b>{T("Manba va litsenziya haqida.")}</b> {e(CREDIT)}</p>
<p>{T("Video darslar, tarqatma materiallar va qo'shimcha resurslar «Ezgulik saboqlari» raqamli platformasida joylashtiriladi.")}</p>
<p>© {B["year"]}</p></div></section>''')

# ---------- Mundarija
rows = []
front = [("", T("So'zboshi"), "", "intro"), ("", T("Qo'llanmadan qanday foydalanish kerak"), "", "howto"), ("", T("Qadriyatlar va ko'nikmalar xaritasi"), "", "map")]
for n, t, s, k in front:
    rows.append(f'<tr><td class="n"></td><td><div class="t">{e(t)}</div></td><td class="ag"></td><td class="p">{PAGES.get(k,"")}</td></tr>')
for i, l in enumerate(L):
    c = ACC[i % 4]
    rows.append(f'<tr><td class="n"><span class="dot" style="background:{c}">{l["num"]}</span></td><td><div class="t">{e(l["title"])}</div><div class="s">{e(l["question"])}</div></td><td class="ag">{e(l["age"])}<br>{e(l["time"])}</td><td class="p">{PAGES.get(l["id"],"")}</td></tr>')
rows.append(f'<tr><td class="n"></td><td><div class="t">{T("Ilovalar: atamalar lug‘ati va kuzatuv varaqasi")}</div></td><td class="ag"></td><td class="p">{PAGES.get("app","")}</td></tr>')
h.append(f'<section class="pg"><h2 class="sec">Mundarija</h2><table class="toc">{"".join(rows)}</table></section>')

# ---------- So'zboshi
h.append('<section class="pg" id="intro">')
h.append(f'<div style="margin:0 0 8mm">{band(840, 30, LAPIS, GOLD, TURQ)}</div>')
for i, (t, ps) in enumerate(INTRO):
    tag = 'h2 class="sec"' if i == 0 else 'h3'
    h.append(f'<{tag}>{e(t)}</{tag.split()[0]}>')
    h.append(f'<span style="position:absolute;font-size:1px;color:rgba(255,255,255,0.01)">@@{"intro" if i==0 else ""}</span>')
    for j, p in enumerate(ps):
        h.append(f'<p class="{"lead" if i==0 and j==0 else ""}">{e(p)}</p>')
h.append('</section>')

# ---------- Foydalanish
cols = [LAPIS, TURQ, POM]
h.append(f'<section class="pg" id="howto"><span style="position:absolute;font-size:1px;color:rgba(255,255,255,0.01)">@@howto</span><h2 class="sec">{T("Qo‘llanmadan qanday foydalanish kerak")}</h2>')
h.append(f'<p class="lead">{T("Har bir dars uch bosqichdan iborat. Ularni birgalikda o‘tish eng samarali, ammo vaqt yetmasa, bosqichlarni alohida kunlarga bo‘lish mumkin.")}</p><div class="stages">')
for (t, d), c in zip(HOWTO, cols):
    h.append(f'<div class="stage" style="background:{c}"><b>{e(t)}</b>{e(d)}</div>')
h.append('</div><h3>Darsdagi yordamchi bo\'limlar</h3><div class="boxes">'.replace("'", "’").replace("’limlar", "‘limlar"))
bc = [TURQ, POM, "#A8761C", LAPIS]
for (t, d), c in zip(BOXES, bc):
    h.append(f'<div class="bx" style="background:{tint(c,.10)}"><b style="color:{c}">{e(t)}</b>{e(d)}</div>')
h.append(f'</div><h3>{T("Ustoz uchun umumiy tavsiyalar")}</h3><ul>')
for t in ["Sinfda xavfsiz va iliq muhit yarating: har bir fikr hurmat bilan tinglanadi, kulgi va masxaraga yo'l qo'yilmaydi.",
          "Bolalarni o'zining shaxsiy yoki oilaviy noxush tajribasini aytishga majburlamang.",
          "Savol bering, tayyor javob bermang. Bola xulosaga o'zi kelsa, u uzoq yodda qoladi.",
          "O'zingiz namuna bo'ling: va'dangizni bajaring, xatoingizni tan oling, har bir bolaga adolatli munosabatda bo'ling.",
          "Darsdan keyin o'rganilgan qadriyatni sinf hayotida eslatib turing: navbatchilik, o'yinlar, tanlovlarda."]:
    h.append(f'<li>{e(T(t))}</li>')
h.append('</ul></section>')

# ---------- Xarita
h.append(f'<section class="pg" id="map" style="--x:1"><span style="position:absolute;font-size:1px;color:rgba(255,255,255,0.01)">@@map</span><h2 class="sec">{T("Qadriyatlar va ko‘nikmalar xaritasi")}</h2><h3 style="margin-top:0">Qadriyatlar</h3><div class="vgrid">')
for k, v in VALUES.items():
    h.append(f'<div><b>{e(k)}.</b> {e(v)}</div>')
h.append(f'</div><h3>{T("Ko‘nikmalar")}</h3><div class="vgrid">')
for k, v in SKILLS.items():
    h.append(f'<div><b>{e(k)}.</b> {e(v)}</div>')
allv = list(VALUES) + list(SKILLS)
h.append(f'</div><h3>{T("Qaysi darsda nima o‘rganiladi")}</h3><table class="matrix"><tr><th class="l">Dars</th><th>Yosh</th>' + ''.join(f'<th class="v">{e(v)}</th>' for v in allv) + '</tr>')
for l in L:
    h.append(f'<tr><td class="l"><b>{l["num"]}.</b> {e(l["title"])}</td><td>{e(l["age"].replace(" yosh",""))}</td>' + ''.join(f'<td class="y">{"●" if v in l["values"]+l["skills"] else ""}</td>' for v in allv) + '</tr>')
h.append('</table></section>')

# ---------- Darslar
for i, l in enumerate(L):
    c = ACC[i % 4]
    h.append(f'<section class="pg lesson" id="{l["id"]}" style="--a:{c}">')
    h.append(f'<div class="lhead" style="background:{c}">{pat_svg("p"+l["id"], "#ffffff", .13)}<div class="row">{medallion(l["num"], 92, tint("#000000", .18), GOLD)}<div><div class="th">{e(l["theme"])}</div><h2>{e(l["title"])}</h2></div></div></div>')
    h.append(f'<span style="position:absolute;font-size:1px;color:rgba(255,255,255,0.01)">@@{l["id"]}</span>')
    side = f'<div class="side" style="background:{tint(c,.09)}">'
    side += f'<div class="m"><span>Yosh</span>{e(l["age"])}</div><div class="m"><span>Davomiyligi</span>{e(l["time"])}</div>'
    side += '<div class="m"><span>Qadriyatlar</span>' + ''.join(f'<i class="chip" style="font-style:normal;background:{c};color:#fff">{e(v)}</i>' for v in l["values"]) + '</div>'
    side += f'<div class="m"><span>{T("Ko‘nikmalar")}</span>' + ''.join(f'<i class="chip" style="font-style:normal;background:#fff;color:{c};border:1px solid {c}">{e(v)}</i>' for v in l["skills"]) + '</div>'
    side += f'<div class="m"><span>{T("Kerakli materiallar")}</span><ul style="margin:1mm 0 0">' + ''.join(f'<li>{e(m)}</li>' for m in l["materials"]) + '</ul></div></div>'
    main = f'<div><div style="font-weight:700;font-size:9pt;color:{c}">Asosiy savol</div><div class="kq">{e(l["question"])}</div>'
    main += f'<div style="font-weight:700;margin-bottom:1.5mm">{T("Dars maqsadlari. Dars oxirida o‘quvchi:")}</div><ul>' + ''.join(f'<li>{e(o)}</li>' for o in l["objectives"]) + '</ul>'
    main += f'<div style="font-weight:700;margin:3mm 0 1.5mm">{T("Dars haqida qisqacha")}</div><p>{e(l["overview"])}</p>'
    pq, pm = l["proverb"]
    main += f'<div class="prov" style="background:{INK}">{pat_svg("q"+l["id"], GOLD, .18)}<div style="position:relative"><div style="font-size:8.5pt;font-weight:700;color:{GOLD}">Hikmat</div><div class="q">«{e(pq.rstrip("."))}»</div><small>{e(pm)}</small></div></div></div>'
    h.append(f'<div class="meta">{side}{main}</div>')
    for key, name in (("start", "Boshlaymiz"), ("learn", T("O'rganamiz")), ("reflect", "Mulohaza qilamiz")):
        s = l[key]
        h.append(f'<div class="st"><div class="hd" style="border-color:{c}"><h3 style="color:{c}">{e(name)}</h3><span style="color:{c}">{s["mins"]} daqiqa</span></div><ol class="steps">' + ''.join(f'<li>{e(x)}</li>' for x in s["steps"]) + '</ol></div>')
    if l["extra"]:
        x = l["extra"]
        h.append(f'<div class="story" style="border-color:{c}"><h4 style="color:{c}">{e(x["title"])}</h4>' + ''.join(f'<p>{e(p)}</p>' for p in x["text"]) + '</div>')
    h.append(f'<div class="card" style="background:{tint(TURQ,.10)}"><h4 style="color:{TURQ}"><i>{icon("tip",TURQ)}</i>Ustozga maslahat</h4><ul>' + ''.join(f'<li>{e(g)}</li>' for g in l["guide"]) + '</ul></div>')
    h.append(f'<div class="card" style="background:{tint(POM,.08)}"><h4 style="color:{POM}"><i>{icon("fam",POM)}</i>Oila bilan</h4><p style="margin:0">{e(l["family"])}</p></div>')
    h.append(f'<div class="card" style="background:{tint("#A8761C",.10)}"><h4 style="color:#8a5f12"><i>{icon("ext","#A8761C")}</i>{T("Qo‘shimcha faoliyat")}</h4><p style="margin:0">{e(l["extension"])}</p></div>')
    h.append('</section>')

# ---------- Ilovalar
h.append(f'<section class="pg" id="app"><h2 class="sec">{T("Atamalar lug‘ati")}</h2><span style="position:absolute;font-size:1px;color:rgba(255,255,255,0.01)">@@app</span><dl class="gl">')
for k, v in GL:
    h.append(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>')
h.append('</dl></section>')
h.append(f'<section class="pg"><h2 class="sec">{T("O‘qituvchi kuzatuv varaqasi")}</h2><p>{T("Har bir darsdan so‘ng sinfdagi o‘zgarishlarni qayd eting. Bu varaqni nusxa ko‘chirib, har dars uchun alohida foydalanishingiz mumkin.")}</p>')
h.append(f'<p><b>Dars:</b> ______________________ &nbsp; <b>Sana:</b> ____________ &nbsp; <b>Sinf:</b> ______</p><table class="obs"><tr><th style="width:55%">{T("Ko‘rsatkich")}</th><th>{T("Ha")}</th><th>Qisman</th><th>{T("Hali yo‘q")}</th></tr>')
for t in ["O'quvchilar asosiy savolga o'z so'zi bilan javob bera oldi", "Guruh ishida hamma ishtirok etdi", "O'quvchilar bir-birining fikrini hurmat bilan tingladi", "Hikmatning ma'nosini to'g'ri tushuntirdi", "Amaliy va'da yoki qaror qabul qilindi", "Oila bilan topshirig'i bajarildi"]:
    h.append(f'<tr><td>{e(T(t))}</td><td></td><td></td><td></td></tr>')
h.append(f'</table><h3>{T("Kuzatuvlarim va keyingi qadamlar")}</h3>' + '<div style="border-bottom:1px solid #cfd6e4;height:9mm"></div>' * 8 + '</section>')

# ---------- Orqa muqova
h.append(f'''<section class="back"><svg class="bg" style="position:absolute;inset:0" viewBox="0 0 210 297" preserveAspectRatio="xMidYMid slice" width="100%" height="100%">
<defs>{girih_pattern("bg2", "#ffffff", 0.45, 26, .35)}</defs><rect width="210" height="297" fill="url(#bg2)"/>
{rosette(105, 110, 46, GOLD, LAPIS, POM, TURQ)}</svg>
<div style="position:absolute;left:25mm;right:25mm;top:175mm;text-align:center">
<div class="ph" style="font-size:22pt;margin-bottom:5mm">«{T("Qush uyasida ko'rganini qiladi")}»</div>
<p style="font-size:11pt">{T("«Ezgulik saboqlari» — boshlang'ich sinf o'qituvchilari uchun halollik, adolat, mehr-oqibat, bag'rikenglik va qonunga hurmat ruhida tarbiyalashga qaratilgan 10 ta tayyor dars ishlanmasi. Har bir darsda o'yin, hikoya, guruh ishi, oila bilan topshiriq va xalq hikmati mavjud.")}</p></div>
<div style="position:absolute;bottom:0;left:0;right:0">{band(840, 46, GOLD, POM, LAPIS, "#127a7a")}</div></section>''')
h.append('</body></html>')
open(sys.argv[1], 'w').write("\n".join(h))
