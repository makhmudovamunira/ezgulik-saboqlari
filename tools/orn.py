# Milliy naqsh SVG elementlari (girih, suzana rozetkasi, hoshiya)
import math

LAPIS = "#16408F"; TURQ = "#1A9C9C"; POM = "#C23440"; GOLD = "#D9A441"; INK = "#14213D"


def star8(cx, cy, r, inner=0.72):
    pts = []
    for i in range(16):
        a = math.pi / 8 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return " ".join(pts)


def girih_pattern(pid, stroke, sw=1.2, size=80, opacity=1):
    s = size; h = s / 2; r = s * 0.30
    # sakkiz qirrali yulduz + tutashtiruvchi chiziqlar
    sq1 = f"{h-r},{h-r} {h+r},{h-r} {h+r},{h+r} {h-r},{h+r}"
    d = r * math.sqrt(2)
    sq2 = f"{h},{h-d} {h+d},{h} {h},{h+d} {h-d},{h}"
    return f'''<pattern id="{pid}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">
<g fill="none" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}" stroke-linejoin="round">
<polygon points="{sq1}"/><polygon points="{sq2}"/>
<circle cx="{h}" cy="{h}" r="{r*0.42:.2f}"/>
<line x1="0" y1="0" x2="{h-r}" y2="{h-r}"/><line x1="{s}" y1="0" x2="{h+r}" y2="{h-r}"/>
<line x1="0" y1="{s}" x2="{h-r}" y2="{h+r}"/><line x1="{s}" y1="{s}" x2="{h+r}" y2="{h+r}"/>
<line x1="{h}" y1="0" x2="{h}" y2="{h-d}"/><line x1="{h}" y1="{s}" x2="{h}" y2="{h+d}"/>
<line x1="0" y1="{h}" x2="{h-d}" y2="{h}"/><line x1="{s}" y1="{h}" x2="{h+d}" y2="{h}"/>
</g></pattern>'''


def rosette(cx, cy, R, c1=GOLD, c2=TURQ, c3=POM, bg="none"):
    """Suzana uslubidagi rozetka."""
    out = [f'<g>']
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{bg}" stroke="{c1}" stroke-width="{R*0.02:.2f}"/>')
    # tashqi barglar
    n = 16
    for i in range(n):
        a = 360 / n * i
        out.append(f'<ellipse cx="{cx}" cy="{cy - R*0.72:.2f}" rx="{R*0.13:.2f}" ry="{R*0.24:.2f}" fill="{c3 if i%2 else c1}" transform="rotate({a} {cx} {cy})"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.5:.2f}" fill="none" stroke="{c2}" stroke-width="{R*0.03:.2f}"/>')
    n = 8
    for i in range(n):
        a = 360 / n * i + 22.5
        out.append(f'<path d="M{cx},{cy} q{R*0.16:.2f},{-R*0.22:.2f} 0,{-R*0.44:.2f} q{-R*0.16:.2f},{R*0.22:.2f} 0,{R*0.44:.2f}z" fill="{c2}" transform="rotate({a} {cx} {cy})"/>')
    out.append(f'<polygon points="{star8(cx, cy, R*0.2)}" fill="{c1}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.07:.2f}" fill="{c3}"/>')
    for i in range(24):
        a = math.radians(15 * i)
        out.append(f'<circle cx="{cx + R*0.9*math.cos(a):.2f}" cy="{cy + R*0.9*math.sin(a):.2f}" r="{R*0.025:.2f}" fill="{c2}"/>')
    out.append('</g>')
    return "".join(out)


def band(w, h, c1=LAPIS, c2=GOLD, c3=TURQ, bg="none"):
    """Gorizontal hoshiya: yulduz va romb almashinuvi."""
    step = h * 1.6
    n = int(w / step) + 2
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" preserveAspectRatio="xMidYMid slice">']
    if bg != "none":
        out.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')
    out.append(f'<line x1="0" y1="1" x2="{w}" y2="1" stroke="{c2}" stroke-width="1.2"/><line x1="0" y1="{h-1}" x2="{w}" y2="{h-1}" stroke="{c2}" stroke-width="1.2"/>')
    for i in range(n):
        x = i * step
        out.append(f'<polygon points="{star8(x, h/2, h*0.34)}" fill="{c1}"/>')
        out.append(f'<circle cx="{x}" cy="{h/2}" r="{h*0.09:.2f}" fill="{c2}"/>')
        mx = x + step / 2
        out.append(f'<polygon points="{mx},{h*0.28:.2f} {mx+h*0.16:.2f},{h/2} {mx},{h*0.72:.2f} {mx-h*0.16:.2f},{h/2}" fill="{c3}"/>')
    out.append('</svg>')
    return "".join(out)


def medallion(num, size=120, fill=LAPIS, ring=GOLD, txt="#fff"):
    c = size / 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">
<polygon points="{star8(c, c, c*0.98, 0.80)}" fill="{ring}"/>
<polygon points="{star8(c, c, c*0.86, 0.80)}" fill="{fill}"/>
<circle cx="{c}" cy="{c}" r="{c*0.55:.2f}" fill="none" stroke="{ring}" stroke-width="1.5" stroke-dasharray="2 3"/>
<text x="{c}" y="{c + c*0.2:.2f}" text-anchor="middle" font-family="Philosopher" font-weight="700" font-size="{c*0.62:.1f}" fill="{txt}">{num}</text></svg>'''
