"""Gera a pasta completa da marca Fornada de Amor.
uso: python3 build.py <pasta-de-saida>
Escreve os SVGs e um jobs.json para o render.js exportar os PNGs."""
import sys, os, json, math, re, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand as B
from brand import C, F, heart_d, symbol, svg, wordmark, tagline, scallop_d

OUT = sys.argv[1]
JOBS = []
DPI = 300 / 25.4  # px por mm a 300 dpi


def save(rel, content, png=None, bg=None):
    """png: None | ('px', escala) | ('mm', dpi_px_por_mm)"""
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if rel.endswith(".svg"):  # 2 casas decimais bastam (0,01 unidade)
        content = re.sub(r"-?\d+\.\d{3,}", lambda m: ("%.2f" % float(m.group())).rstrip("0").rstrip("."), content)
    open(path, "w").write(content)
    if png:
        w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', content).groups())
        k = png[1]
        prel = rel.replace("/svg/", "/png/").replace(".svg", ".png")
        ppath = os.path.join(OUT, prel)
        os.makedirs(os.path.dirname(ppath), exist_ok=True)
        JOBS.append({"in": path, "out": ppath, "w": round(w * k), "h": round(h * k), "bg": bg})


def T(key, text, size, x, y, color, anchor="start", tracking=0):
    d, w = F(key).path(text, size, x, y, anchor=anchor, tracking=tracking)
    return f'<path d="{d}" fill="{color}"/>'


def circle_d(cx, cy, r):
    return f"M{cx - r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0 Z"


# ============================================================ ilustrações (produtos)
def illus(kind, x, y, s=1, rot=0, flat=None, detail=None):
    """Ilustrações chapadas 100x100 dos produtos. flat=cor -> versão monocromática."""
    f = (lambda c: flat) if flat else (lambda c: c)
    dc = detail or C["creme"]
    g = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s}) translate(-50,-50)">']
    if kind == "cookie":
        g.append(f'<path d="M50,8 C74,8 92,26 92,50 C92,62 87,73 79,80 C76,74 70,72 66,76 C62,80 64,87 68,90 C62,92 56,93 50,93 C26,93 8,74 8,50 C8,26 26,8 50,8 Z" fill="{f(C["caramelo"])}"/>')
        if not flat:
            g.append(f'<path d="M50,15 C70,15 85,30 85,50" fill="none" stroke="#D99559" stroke-width="5" stroke-linecap="round" opacity=".7"/>')
        for cx, cy, r in [(34, 34, 7), (60, 30, 6), (30, 60, 6.5), (54, 56, 7.5), (72, 52, 5), (44, 78, 5.5)]:
            g.append(f'<path d="M{cx-r},{cy} q{r*0.2},{-r*1.1} {r},{-r} q{r*0.9},{0} {r},{r*0.9} q{-r*0.1},{r*0.9} {-r},{r} q{-r*0.9},{-0.1} {-r},{-r*0.9}z" fill="{C["chocolate"] if not flat else dc}"/>')
    elif kind == "rosquinha":
        g.append(f'<path d="{circle_d(50,50,42)} {circle_d(50,50,13)}" fill="{f("#F3DFC2")}" fill-rule="evenodd"/>')
        g.append(f'<path d="{circle_d(50,50,13)}" fill="{f(C["amor"])}"/>' if not flat else "")
        if not flat:
            g.append(f'<path d="{circle_d(50,50,42)} {circle_d(50,50,18)}" fill="none" stroke="#E7C9A0" stroke-width="3"/>')
            rnd = random.Random(3)
            for _ in range(26):
                a = rnd.uniform(0, 6.28); r = rnd.uniform(22, 38)
                g.append(f'<circle cx="{50+r*math.cos(a):.1f}" cy="{50+r*math.sin(a):.1f}" r="1.9" fill="#FFFFFF"/>')
            g.append(f'<path d="M45,44 q4,-3 8,-1" stroke="#E86A72" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif kind == "paodequeijo":
        g.append(f'<path d="M14,70 C8,48 22,20 50,18 C78,16 94,42 88,66 C85,80 70,86 50,86 C30,86 17,82 14,70 Z" fill="{f(C["queijo"])}"/>')
        if not flat:
            g.append(f'<path d="M26,40 C32,30 42,26 52,26" stroke="#F7D58A" stroke-width="6" fill="none" stroke-linecap="round"/>')
            for cx, cy, r in [(40, 50, 4), (62, 44, 5), (70, 64, 4), (34, 68, 3.5), (54, 70, 4.5)]:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#D68F2C"/>')
        else:
            for cx, cy, r in [(40, 50, 4), (62, 44, 5), (70, 64, 4), (34, 68, 3.5), (54, 70, 4.5)]:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dc}"/>')
    elif kind == "palito":
        g.append(f'<g transform="rotate(-35 50 50)"><rect x="12" y="36" width="76" height="28" rx="8" fill="{f("#EFC46A")}"/>')
        if not flat:
            g.append('<rect x="12" y="36" width="76" height="8" rx="4" fill="#F7DB97"/>')
        for cx, cy in [(24, 50), (38, 56), (50, 46), (62, 55), (76, 48), (32, 44), (70, 58)]:
            g.append(f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="{"#5F7A3A" if not flat else dc}"/>')
        g.append("</g>")
    elif kind == "coracao":
        g.append(f'<path d="{heart_d(50, 50, 80)}" fill="{f(C["amor"])}"/>')
    g.append("</g>")
    return "".join(g)


# ============================================================ ícones (linha, 48px, traço 3)
ICON_STROKE = 3.2
def icon(kind, color=None, accent=None):
    c = color or C["chocolate"]; a = accent or C["amor"]
    st = f'fill="none" stroke="{c}" stroke-width="{ICON_STROKE}" stroke-linecap="round" stroke-linejoin="round"'
    p = {
        "cookie": f'<path d="M24,6 A18,18 0 1 0 42,26 A6,6 0 0 1 35,19 A6,6 0 0 1 28,10 A4,4 0 0 1 24,6 Z" {st}/>'
                  f'<circle cx="17" cy="20" r="2.4" fill="{a}"/><circle cx="26" cy="27" r="2.4" fill="{a}"/><circle cx="16" cy="32" r="2.4" fill="{a}"/><circle cx="31" cy="35" r="2.4" fill="{a}"/>',
        "rosquinha": f'<circle cx="24" cy="24" r="17" {st}/><circle cx="24" cy="24" r="6" fill="{a}"/>',
        "paodequeijo": f'<path d="M8,32 C6,20 14,10 24,10 C35,10 43,19 40,32 C39,37 33,39 24,39 C15,39 9,37 8,32 Z" {st}/>'
                       f'<circle cx="19" cy="24" r="2.2" fill="{a}"/><circle cx="29" cy="21" r="2.2" fill="{a}"/><circle cx="27" cy="31" r="2.2" fill="{a}"/>',
        "palito": f'<rect x="7" y="18" width="34" height="12" rx="5" transform="rotate(-35 24 24)" {st}/>'
                  f'<circle cx="18" cy="28" r="1.8" fill="{a}"/><circle cx="24" cy="24" r="1.8" fill="{a}"/><circle cx="30" cy="20" r="1.8" fill="{a}"/>',
        "coracao": f'<path d="{heart_d(24, 25, 34)}" {st}/>',
        "casa": f'<path d="M7,22 L24,8 L41,22" {st}/><path d="M12,19 V40 H36 V19" {st}/><path d="{heart_d(24, 30, 10)}" fill="{a}"/>',
        "forno": f'<path d="M10,40 V26 A14,14 0 0 1 38,26 V40" {st}/><path d="M6,40 H42" {st}/><path d="{heart_d(24, 30, 11)}" fill="{a}"/>',
        "encomenda": f'<path d="M8,16 L24,8 L40,16 V34 L24,42 L8,34 Z" {st}/><path d="M8,16 L24,24 L40,16 M24,24 V42" {st}/><path d="{heart_d(32, 27, 8)}" fill="{a}"/>',
        "sacola": f'<path d="M9,16 H39 L37,42 H11 Z" {st}/><path d="M17,20 V13 A7,7 0 0 1 31,13 V20" {st}/><path d="{heart_d(24, 30, 11)}" fill="{a}"/>',
        "relogio": f'<circle cx="24" cy="25" r="16" {st}/><path d="M24,16 V25 L30,29" {st}/><path d="M20,5 H28" {st}/>',
        "mensagem": f'<path d="M8,12 H40 V32 H22 L13,40 V32 H8 Z" {st}/><circle cx="17" cy="22" r="2" fill="{a}"/><circle cx="24" cy="22" r="2" fill="{a}"/><circle cx="31" cy="22" r="2" fill="{a}"/>',
        "trigo": f'<path d="M24,42 V10" {st}/>' + "".join(
            f'<path d="M24,{y} C18,{y-2} 16,{y-7} 17,{y-10} C22,{y-9} 24,{y-5} 24,{y}" {st}/><path d="M24,{y} C30,{y-2} 32,{y-7} 31,{y-10} C26,{y-9} 24,{y-5} 24,{y}" {st}/>'
            for y in (36, 27, 18)),
        "leite": f'<path d="M18,6 H30 V12 L35,19 V42 H13 V19 L18,12 Z" {st}/><path d="M13,26 H35" {st}/><path d="{heart_d(24, 34, 9)}" fill="{a}"/>',
        "estrela": f'<path d="M24,7 L29,18 L41,19 L32,27 L35,39 L24,33 L13,39 L16,27 L7,19 L19,18 Z" {st}/>',
    }[kind]
    return p

ICONS = [("cookie", "Cookie"), ("rosquinha", "Rosquinha"), ("paodequeijo", "Pão de queijo"), ("palito", "Palito"),
         ("coracao", "Carinho"), ("casa", "Caseiro"), ("forno", "Forno"), ("encomenda", "Encomenda"),
         ("sacola", "Retirada"), ("relogio", "Prazo"), ("mensagem", "Pedido"), ("trigo", "Contém glúten"),
         ("leite", "Contém lactose"), ("estrela", "Avaliação")]


# ============================================================ padrões
def pattern_tile(bg=C["creme"], s=240, muted=False):
    items = [("cookie", 48, 50, .62, -12), ("coracao", 140, 34, .22, 10), ("paodequeijo", 205, 92, .50, 6),
             ("coracao", 30, 140, .18, -14), ("rosquinha", 118, 140, .54, 0), ("palito", 50, 222, .55, 0),
             ("coracao", 200, 176, .17, 18), ("coracao", 150, 228, .14, -6)]
    out = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for k, x, y, sc, r in items:
        for dx in (-s, 0, s):
            for dy in (-s, 0, s):
                out.append(illus(k, x + dx, y + dy, sc, r, flat=muted or None, detail=bg))
    return out


def pattern_fill(w, h, pid="padrao", bg=C["creme"], muted=None, scale=1):
    tile = "".join(pattern_tile(bg, 240, muted))
    return (f'<defs><pattern id="{pid}" width="240" height="240" patternUnits="userSpaceOnUse" patternTransform="scale({scale})">'
            f'{tile}</pattern></defs><rect width="{w}" height="{h}" fill="url(#{pid})"/>')


def stripes(w, h, pid="toldo", a=C["amor"], b=C["creme"], sw=14):
    return (f'<defs><pattern id="{pid}" width="{sw*2}" height="10" patternUnits="userSpaceOnUse">'
            f'<rect width="{sw*2}" height="10" fill="{b}"/><rect width="{sw}" height="10" fill="{a}"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#{pid})"/>')


def awning(x, y, w, n, h, a=C["amor"], b=C["creme"]):
    """Toldo de padaria com festões."""
    sw = w / n
    out = []
    for i in range(n):
        col = a if i % 2 == 0 else b
        x0 = x + i * sw
        out.append(f'<path d="M{x0},{y} h{sw} v{h} a{sw/2},{sw/2} 0 0 1 {-sw},0 z" fill="{col}"/>')
    return "".join(out)


# ============================================================ 01 logo
def build_logo():
    themes = ["positivo", "negativo", "mono-chocolate", "mono-branco", "vermelho"]
    for t in themes:
        bg = {"negativo": None, "mono-branco": None, "vermelho": None}.get(t)
        prev_bg = {"mono-branco": C["chocolate"]}.get(t)
        save(f"01-logo/svg/principal/fda-principal-{t}.svg", B.lockup_vertical(t if t != "positivo" else "positivo"), ("px", 2), prev_bg)
        save(f"01-logo/svg/horizontal/fda-horizontal-{t}.svg", B.lockup_horizontal(t), ("px", 2), prev_bg)
        save(f"01-logo/svg/selo/fda-selo-{t}.svg", B.seal(t), ("px", 1.5), prev_bg)
        th = B.THEMES[t]
        save(f"01-logo/svg/simbolo/fda-simbolo-{t}.svg",
             svg(200, 200, symbol(0, 0, 1, roof=th["main"], accent=th["accent"], glow=th["bg"] or C["creme"], mono=th.get("mono")), bg=th["bg"]),
             ("px", 5), prev_bg)
        wm, w, h = wordmark(10, 10, 1, main=th["main"], script=th["accent"], anchor="start")
        save(f"01-logo/svg/assinatura/fda-assinatura-{t}.svg", svg(round(w + 50), round(h + 20), wm, bg=th["bg"]), ("px", 2), prev_bg)

    # favicon / ícones de app
    fav = svg(64, 64, f'<rect width="64" height="64" rx="14" fill="{C["amor"]}"/>' +
              symbol(6, 5, 0.26, mono=C["creme"]))
    save("01-logo/favicon/favicon.svg", fav)
    JOBS.append({"in": os.path.join(OUT, "01-logo/favicon/favicon.svg"), "out": os.path.join(OUT, "01-logo/favicon/favicon-32.png"), "w": 32, "h": 32})
    JOBS.append({"in": os.path.join(OUT, "01-logo/favicon/favicon.svg"), "out": os.path.join(OUT, "01-logo/favicon/favicon-512.png"), "w": 512, "h": 512})
    app = svg(180, 180, f'<rect width="180" height="180" fill="{C["creme"]}"/>' + symbol(22, 18, 0.68))
    save("01-logo/favicon/apple-touch-icon.svg", app)
    JOBS.append({"in": os.path.join(OUT, "01-logo/favicon/apple-touch-icon.svg"), "out": os.path.join(OUT, "01-logo/favicon/apple-touch-icon-180.png"), "w": 180, "h": 180})

    # construção: grade, área de proteção e tamanho mínimo
    W, H = 1200, 840
    lock = B.lockup_vertical("positivo")
    inner = re.search(r"</title>(.*)</svg>", lock, re.S).group(1)
    x0, y0 = 220, 130
    body = [f'<rect width="{W}" height="{H}" fill="{C["creme"]}"/>']
    # grade
    for i in range(0, W, 40):
        body.append(f'<path d="M{i},0 V{H}" stroke="{C["farinha"]}" stroke-width="1"/>')
    for j in range(0, H, 40):
        body.append(f'<path d="M0,{j} H{W}" stroke="{C["farinha"]}" stroke-width="1"/>')
    body.append(f'<g transform="translate({x0},{y0})">{inner}</g>')
    # medida x = largura do forno (96 unidades)
    xu = 96
    box = (x0 + 6, y0 + 28, 748, 472)
    body.append(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="none" stroke="{C["amor"]}" stroke-width="2" stroke-dasharray="8 6"/>')
    body.append(f'<rect x="{box[0]-xu}" y="{box[1]-xu*0.5}" width="{box[2]+2*xu}" height="{box[3]+xu}" fill="none" stroke="{C["caramelo"]}" stroke-width="2"/>')
    body.append(T("sans", "ÁREA DE PROTEÇÃO = x", 20, box[0] - xu, box[1] - xu * 0.5 - 12, C["caramelo"], tracking=.12))
    body.append(T("sans", "x = largura da boca do forno", 20, W - 40, H - 30, C["cacau"], anchor="end", tracking=.04))
    # x indicador
    fx = x0 + 280 + 52
    yy = y0 + 36 + 202
    body.append(f'<path d="M{fx},{yy} h96" stroke="#1F7AE0" stroke-width="3"/><path d="M{fx},{yy-8} v16 M{fx+96},{yy-8} v16" stroke="#1F7AE0" stroke-width="3"/>')
    body.append(T("display", "x", 34, fx - 22, yy + 10, "#1F7AE0", anchor="middle"))
    save("01-logo/construcao-area-de-protecao.svg", svg(W, H, "".join(body)), ("px", 1))

    # tamanhos mínimos
    W, H = 1200, 360
    body = [f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    specs = [("principal", "25 mm / 120 px", B.lockup_vertical("positivo"), 120, 90),
             ("horizontal", "35 mm / 160 px", B.lockup_horizontal("positivo"), 160, 63),
             ("selo", "20 mm / 96 px", B.seal("positivo"), 96, 96),
             ("símbolo", "8 mm / 24 px", svg(200, 200, symbol()), 24, 24)]
    x = 60
    for name, label, s_, w, h in specs:
        inner = re.search(r"<svg[^>]*>(.*)</svg>", s_, re.S).group(1)
        vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s_).groups()
        body.append(f'<svg x="{x}" y="{200-h}" width="{w}" height="{h}" viewBox="0 0 {vb[0]} {vb[1]}">{inner}</svg>')
        body.append(T("sans", name.upper(), 18, x, 250, C["chocolate"], tracking=.12))
        body.append(T("sans6", label, 20, x, 280, C["cacau"]))
        x += max(w, 200) + 90
    save("01-logo/tamanho-minimo.svg", svg(W, H, "".join(body)), ("px", 2))

    # usos incorretos
    cells = []
    vinner = re.search(r"</title>(.*)</svg>", B.lockup_vertical("positivo"), re.S).group(1)
    def cell(i, label, content, bg="#FFFFFF"):
        cx, cy = (i % 3) * 400, (i // 3) * 400
        return (f'<g transform="translate({cx},{cy})"><rect x="10" y="10" width="380" height="380" rx="18" fill="{bg}"/>'
                f'<svg x="40" y="30" width="320" height="300" viewBox="0 0 760 568" overflow="visible">{content}</svg>'
                f'<path d="M30,352 l18,18 M48,352 l-18,18" stroke="{C["amor"]}" stroke-width="4" stroke-linecap="round"/>'
                f'{T("sans6", label, 20, 62, 369, C["chocolate"])}</g>')
    cells.append(cell(0, "Não distorcer", f'<g transform="translate(-140,0) scale(1.4,0.8) translate(0,120)">{vinner}</g>'))
    cells.append(cell(1, "Não girar", f'<g transform="rotate(-18 380 320)">{vinner}</g>'))
    cells.append(cell(2, "Não trocar as cores", vinner.replace(C["chocolate"], "#2F6FD6").replace(C["amor"], "#2DB34A")))
    cells.append(cell(3, "Não aplicar sombras/efeitos",
                      f'<defs><filter id="sh"><feDropShadow dx="14" dy="14" stdDeviation="4" flood-color="#000" flood-opacity=".55"/></filter></defs><g filter="url(#sh)">{vinner}</g>'))
    cells.append(cell(4, "Não usar em fundo poluído",
                      f'<defs><pattern id="pp" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="{C["queijo"]}"/><circle cx="30" cy="30" r="22" fill="{C["amor"]}"/></pattern></defs><rect x="-40" y="-40" width="840" height="720" fill="url(#pp)"/>{vinner}'))
    cells.append(cell(5, "Não trocar a tipografia",
                      re.sub(r'<path transform="translate[^>]*/>', "", vinner, count=2) +
                      f'<text x="380" y="420" text-anchor="middle" font-family="Impact, Arial Black, sans-serif" font-size="120" fill="{C["chocolate"]}">Fornada</text>'
                      f'<text x="380" y="520" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="80" fill="{C["amor"]}">de Amor</text>'))
    save("01-logo/usos-incorretos.svg", svg(1200, 800, f'<rect width="1200" height="800" fill="{C["creme"]}"/>' + "".join(cells)), ("px", 1))


# ============================================================ 02 cores
PALETTE = [
    ("Chocolate Forno", "chocolate", "Primária · logo, títulos e textos"),
    ("Vermelho Amor", "amor", "Primária · coração, destaques e chamadas"),
    ("Creme Massa", "creme", "Fundo principal · respiro"),
    ("Caramelo Casquinha", "caramelo", "Secundária · subtítulos e detalhes"),
    ("Dourado Queijo", "queijo", "Secundária · linha de salgados"),
    ("Rosa Glacê", "glace", "Apoio · linha de doces e fundos suaves"),
    ("Cacau", "cacau", "Neutra · texto secundário"),
    ("Farinha", "farinha", "Neutra · linhas e divisores"),
]

def hex_rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def rgb_cmyk(r, g, b):
    r, g, b = r / 255, g / 255, b / 255
    k = 1 - max(r, g, b)
    if k >= 1: return (0, 0, 0, 100)
    return tuple(round(v * 100) for v in ((1-r-k)/(1-k), (1-g-k)/(1-k), (1-b-k)/(1-k), k))

def lum(h):
    def ch(c):
        c /= 255; return c/12.92 if c <= .03928 else ((c+.055)/1.055) ** 2.4
    r, g, b = hex_rgb(h); return .2126*ch(r) + .7152*ch(g) + .0722*ch(b)

def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)

def build_cores():
    W, H = 1600, 980
    body = [f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    body.append(T("display", "Paleta de cores", 56, 70, 110, C["chocolate"]))
    body.append(T("sans6", "Fornada de Amor · sistema cromático", 24, 72, 150, C["cacau"]))
    for i, (name, key, use) in enumerate(PALETTE):
        col, row = i % 4, i // 4
        x, y = 70 + col * 370, 200 + row * 380
        hx = C[key]; r, g, b = hex_rgb(hx); cm = rgb_cmyk(r, g, b)
        stroke = f' stroke="{C["farinha"]}" stroke-width="2"' if key in ("creme", "farinha") else ""
        body.append(f'<rect x="{x}" y="{y}" width="340" height="190" rx="20" fill="{hx}"{stroke}/>')
        tc = C["creme"] if lum(hx) < .2 else C["chocolate"]
        body.append(T("sans", hx.upper(), 26, x + 24, y + 166, tc, tracking=.06))
        body.append(T("serif", name, 30, x, y + 238, C["chocolate"]))
        body.append(T("body", f"RGB {r} {g} {b}", 20, x, y + 272, C["cacau"]))
        body.append(T("body", f"CMYK {cm[0]} {cm[1]} {cm[2]} {cm[3]}", 20, x, y + 298, C["cacau"]))
        body.append(T("body", use, 18, x, y + 326, C["cacau"]))
    save("02-cores/paleta.svg", svg(W, H, "".join(body)), ("px", 1))

    # proporção
    W, H = 1600, 260
    parts = [("creme", 55), ("chocolate", 25), ("amor", 10), ("caramelo", 4), ("queijo", 3), ("glace", 3)]
    x = 70; body = [f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    for k, p in parts:
        w = (W - 140) * p / 100
        body.append(f'<rect x="{x}" y="40" width="{w}" height="120" fill="{C[k]}"/>')
        if p >= 10:
            body.append(T("sans", f"{p}%", 26, x + 20, 140, C["creme"] if lum(C[k]) < .2 else C["chocolate"]))
        x += w
    body.append(f'<rect x="70" y="40" width="{W-140}" height="120" fill="none" stroke="{C["farinha"]}" stroke-width="2"/>')
    body.append(T("sans6", "Proporção recomendada: muito Creme (respiro), Chocolate para estrutura, Vermelho Amor só onde há emoção.", 22, 70, 210, C["cacau"]))
    save("02-cores/proporcao.svg", svg(W, H, "".join(body)), ("px", 1))

    css = [":root {"]
    for name, key, use in PALETTE:
        css.append(f"  --fda-{key}: {C[key]}; /* {name} — {use} */")
    css.append(f"  --fda-kraft: {C['kraft']}; /* Kraft — suporte de embalagem */")
    css += ["", "  --fda-fonte-titulo: 'Fraunces', Georgia, serif;",
            "  --fda-fonte-script: 'Dancing Script', cursive;",
            "  --fda-fonte-texto: 'Nunito', 'Helvetica Neue', Arial, sans-serif;",
            "  --fda-fonte-mao: 'Caveat', cursive;", "}", ""]
    save("02-cores/cores.css", "\n".join(css))
    data = {key: {"nome": name, "hex": C[key], "rgb": hex_rgb(C[key]), "cmyk_aproximado": rgb_cmyk(*hex_rgb(C[key])), "uso": use}
            for name, key, use in PALETTE}
    data["kraft"] = {"nome": "Kraft", "hex": C["kraft"], "rgb": hex_rgb(C["kraft"]), "cmyk_aproximado": rgb_cmyk(*hex_rgb(C["kraft"])), "uso": "Suporte de embalagem"}
    save("02-cores/cores.json", json.dumps(data, ensure_ascii=False, indent=2))
    gpl = ["GIMP Palette", "Name: Fornada de Amor", "Columns: 4", "#"]
    for name, key, _ in PALETTE + [("Kraft", "kraft", "")]:
        r, g, b = hex_rgb(C[key]); gpl.append(f"{r:3d} {g:3d} {b:3d}\t{name}")
    save("02-cores/fornada-de-amor.gpl", "\n".join(gpl) + "\n")


# ============================================================ 03 tipografia
def build_tipo():
    W, H = 1600, 1190
    b = [f'<rect width="{W}" height="{H}" fill="{C["creme"]}"/>']
    b.append(T("sans", "TÍTULOS", 20, 80, 100, C["caramelo"], tracking=.2))
    b.append(T("display", "Fraunces", 120, 80, 220, C["chocolate"]))
    b.append(T("serif", "Biscoitos, cookies & pão de queijo", 48, 80, 290, C["chocolate"]))
    b.append(T("body", "Serifada macia: calorosa, artesanal,", 24, 80, 335, C["cacau"]))
    b.append(T("body", "com cara de receita de família.", 24, 80, 365, C["cacau"]))
    b.append(T("sans", "ASSINATURA & AFETO", 20, 860, 100, C["caramelo"], tracking=.2))
    b.append(T("script", "Dancing Script", 96, 860, 210, C["amor"]))
    b.append(T("script", "feito com amor", 60, 860, 285, C["amor"]))
    b.append(T("body", "Só para palavras de emoção.", 24, 860, 335, C["cacau"]))
    b.append(T("body", "Nunca em textos longos.", 24, 860, 365, C["cacau"]))
    b.append(f'<path d="M80,410 H{W-80}" stroke="{C["farinha"]}" stroke-width="2"/>')
    b.append(T("sans", "TEXTO & INFORMAÇÃO", 20, 80, 470, C["caramelo"], tracking=.2))
    b.append(T("sans", "Nunito", 110, 80, 580, C["chocolate"]))
    b.append(T("sans", "Aa Bb Çç Ãã 0123456789 R$", 40, 80, 650, C["chocolate"]))
    b.append(T("body", "Arredondada e legível no miúdo: cardápios,", 24, 80, 705, C["cacau"]))
    b.append(T("body", "etiquetas, validade e legendas nas redes.", 24, 80, 737, C["cacau"]))
    b.append(T("sans", "BILHETINHOS", 20, 860, 470, C["caramelo"], tracking=.2))
    b.append(T("hand", "Caveat", 110, 860, 580, C["chocolate"]))
    b.append(T("hand", "Obrigada pela encomenda! ♥".replace(" ♥", ""), 52, 860, 650, C["cacau"]))
    b.append(T("body", "Letra de mão para recados e detalhes.", 24, 860, 710, C["cacau"]))
    b.append(f'<path d="M80,800 H{W-80}" stroke="{C["farinha"]}" stroke-width="2"/>')
    b.append(T("sans", "HIERARQUIA", 20, 80, 860, C["caramelo"], tracking=.2))
    rows = [("display", "Título — Fraunces 800", 64), ("serif", "Subtítulo — Fraunces 600", 40),
            ("sans", "DESTAQUE — NUNITO 800 · ESPAÇADO", 24), ("body", "Texto corrido — Nunito 400, 16–18 px no digital, 9–11 pt no impresso.", 24)]
    y = 935
    for k, t, s_ in rows:
        b.append(T(k, t, s_, 80, y, C["chocolate"], tracking=(.12 if k == "sans" else 0)))
        y += s_ + 22
    save("03-tipografia/especimes.svg", svg(W, H, "".join(b)), ("px", 1))


# ============================================================ 04 grafismos
def build_grafismos():
    save("04-grafismos/padrao-ilustrado-tile.svg", svg(240, 240, "".join(pattern_tile())), ("px", 4))
    save("04-grafismos/padrao-ilustrado-aplicado.svg", svg(1600, 900, pattern_fill(1600, 900, scale=1.5)), ("px", 1))
    save("04-grafismos/padrao-chocolate-aplicado.svg", svg(1600, 900, pattern_fill(1600, 900, "pc", C["chocolate"], muted="#4F2D20", scale=1.5)), ("px", 1))
    save("04-grafismos/padrao-glace-aplicado.svg", svg(1600, 900, pattern_fill(1600, 900, "pg", C["glace"], muted="#EDB9B1", scale=1.5)), ("px", 1))
    save("04-grafismos/toldo.svg", svg(1600, 200, awning(0, 0, 1600, 20, 120)), ("px", 1))
    # ilustrações individuais
    for k in ("cookie", "rosquinha", "paodequeijo", "palito", "coracao"):
        save(f"04-grafismos/ilustracoes/{k}.svg", svg(100, 100, illus(k, 50, 50)), ("px", 6))
    # ícones
    for k, label in ICONS:
        save(f"04-grafismos/icones/{k}.svg", svg(48, 48, icon(k)), ("px", 4))
    W = 1600; cols = 7; cw = (W - 120) / cols
    b = [f'<rect width="{W}" height="560" fill="#FFFFFF"/>']
    for i, (k, label) in enumerate(ICONS):
        x = 60 + (i % cols) * cw; y = 50 + (i // cols) * 250
        b.append(f'<rect x="{x+10}" y="{y}" width="{cw-20}" height="210" rx="20" fill="{C["creme"]}"/>')
        b.append(f'<g transform="translate({x + cw/2 - 48},{y+30}) scale(2)">{icon(k)}</g>')
        b.append(T("sans6", label, 20, x + cw / 2, y + 175, C["chocolate"], anchor="middle"))
    save("04-grafismos/icones.svg", svg(W, 560, "".join(b)), ("px", 1))


# ============================================================ 05 embalagens
def nested(s_, x, y, w, h):
    inner = re.search(r"<svg[^>]*>(?:<title>.*?</title>)?(.*)</svg>", s_, re.S).group(1)
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s_).groups()
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {vb[0]} {vb[1]}">{inner}</svg>'


def lid_art(S=200):
    """Arte da tampa (mm). Padrão ilustrado + selo ao centro."""
    b = [f'<clipPath id="lidclip"><rect width="{S}" height="{S}"/></clipPath><g clip-path="url(#lidclip)">',
         pattern_fill(S, S, "lidp", scale=0.30), "</g>"]
    b.append(f'<circle cx="{S/2}" cy="{S/2}" r="{S*0.36}" fill="{C["creme"]}"/>')
    b.append(nested(B.seal("positivo"), S*0.17, S*0.17, S*0.66, S*0.66))
    return "".join(b)


def side_art(w, h, label="DOCES & SALGADOS FEITOS EM CASA"):
    b = [f'<rect width="{w}" height="{h}" fill="{C["chocolate"]}"/>',
         awning(0, 0, w, max(6, round(w / 16)), h * 0.18)]
    b.append(T("sans", label, h * 0.105, w / 2, h * 0.71, C["creme"], anchor="middle", tracking=.16))
    for x in (w * 0.1, w * 0.9):
        b.append(f'<path d="{heart_d(x, h*0.67, h*0.14)}" fill="{C["amor"]}"/>')
    return "".join(b)


def build_embalagens():
    S, Hh = 200, 50  # caixa 20 x 20 x 5 cm (tampa)
    # --- faca (dieline) com arte
    M = 20; flap = Hh * 0.8
    Wt = S + 2 * Hh + 2 * M; Ht = S + 2 * Hh + 2 * M + 40
    ox, oy = M + Hh, M + Hh
    b = [f'<rect width="{Wt}" height="{Ht}" fill="#FFFFFF"/>']
    b.append(f'<g transform="translate({ox},{oy})">{lid_art(S)}</g>')
    # laterais
    b.append(f'<g transform="translate({ox},{oy-Hh})"><g transform="rotate(180 {S/2} {Hh/2})">{side_art(S, Hh)}</g></g>')
    b.append(f'<g transform="translate({ox},{oy+S})">{side_art(S, Hh)}</g>')
    b.append(f'<g transform="translate({ox-Hh},{oy}) rotate(90 0 0) translate(0,-{Hh})"><g transform="rotate(180 {S/2} {Hh/2})">{side_art(S, Hh)}</g></g>')
    b.append(f'<g transform="translate({ox+S},{oy}) rotate(-90 0 0) translate(-{S},0)"><g transform="rotate(180 {S/2} {Hh/2})">{side_art(S, Hh)}</g></g>')
    cut = f'stroke="{C["amor"]}" stroke-width="0.6" fill="none"'
    fold = f'stroke="#1F7AE0" stroke-width="0.6" stroke-dasharray="3 2" fill="none"'
    # orelhas de cola nos cantos
    for (cx, cy, rot) in [(ox, oy, 0), (ox+S, oy, 90), (ox+S, oy+S, 180), (ox, oy+S, 270)]:
        b.append(f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="M0,-{Hh} L-{flap*0.5},-{Hh-6} L-{flap*0.55},-6 L0,0" fill="{C["farinha"]}" {cut}/></g>')
    # contorno de corte
    b.append(f'<path d="M{ox},{oy-Hh} H{ox+S} V{oy} H{ox+S+Hh} V{oy+S} H{ox+S} V{oy+S+Hh} H{ox} V{oy+S} H{ox-Hh} V{oy} H{ox} Z" {cut}/>')
    b.append(f'<rect x="{ox}" y="{oy}" width="{S}" height="{S}" {fold}/>')
    ly = Ht - 26
    b.append(f'<path d="M{M},{ly} h14" {cut}/>' + T("body", "corte", 5, M + 17, ly + 1.8, C["chocolate"]))
    b.append(f'<path d="M{M+45},{ly} h14" {fold}/>' + T("body", "vinco/dobra", 5, M + 62, ly + 1.8, C["chocolate"]))
    b.append(T("body", "Tampa 20 × 20 × 5 cm · papel cartão 300 g · sangria 3 mm · arquivo em mm", 5, M + 110, ly + 1.8, C["cacau"]))
    b.append(T("sans", "FACA — TAMPA CAIXA DE PRESENTE", 6, M, 12, C["chocolate"], tracking=.1))
    save("05-embalagens/caixa-tampa-faca.svg", svg(Wt, Ht, "".join(b), unit="mm"), ("mm", 6))

    # --- mockup isométrico da caixa
    W, H = 1400, 1060
    s = 2.6  # px por mm
    Sx = S * s; Hz = Hh * s
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
    O = (W / 2, 110)
    b = [f'<rect width="{W}" height="{H}" fill="{C["glace"]}"/>',
         f'<path d="M{W/2},{O[1]+Hz+14} l{Sx*c30*1.04},{Sx*s30*1.04} l{-Sx*c30*1.04},{Sx*s30*1.04} l{-Sx*c30*1.04},{-Sx*s30*1.04} z" fill="#000" opacity=".10" transform="translate(16,10)"/>']
    # face esquerda (eixo x, máx y)
    ex, ey = O[0] - Sx * c30, O[1] + Sx * s30
    b.append(f'<g transform="matrix({c30},{s30},0,1,{ex},{ey}) scale({s})">{side_art(S, Hh)}</g>')
    b.append(f'<path d="M{ex},{ey} l{Sx*c30},{Sx*s30} v{Hz} l{-Sx*c30},{-Sx*s30} z" fill="#000" opacity=".06"/>')
    # face direita
    rx_, ry_ = O[0], O[1] + Sx  # canto frontal
    b.append(f'<g transform="matrix({c30},{-s30},0,1,{rx_},{ry_}) scale({s})">{side_art(S, Hh)}</g>')
    b.append(f'<path d="M{rx_},{ry_} l{Sx*c30},{-Sx*s30} v{Hz} l{-Sx*c30},{Sx*s30} z" fill="#000" opacity=".16"/>')
    # topo
    b.append(f'<g transform="matrix({c30},{s30},{-c30},{s30},{O[0]},{O[1]}) scale({s})">{lid_art(S)}</g>')
    # fita
    b.append(f'<path d="M{O[0]+Sx*c30/2},{O[1]+Sx*s30/2} l{-Sx*c30},{Sx*s30} v{Hz} l{Sx*c30},{-Sx*s30} z" fill="none"/>')
    b.append(T("display", "Caixa de presente", 44, 70, H - 110, C["chocolate"]))
    b.append(T("sans6", "Tampa 20 × 20 × 5 cm · padrão ilustrado + selo · laterais com toldo", 24, 72, H - 68, C["cacau"]))
    save("05-embalagens/caixa-mockup.svg", svg(W, H, "".join(b)), ("px", 1))

    # --- adesivo/lacre 50 mm
    D = 50
    lac = [f'<circle cx="25" cy="25" r="25" fill="{C["amor"]}"/>',
           f'<circle cx="25" cy="25" r="22.6" fill="none" stroke="{C["creme"]}" stroke-width=".5" stroke-dasharray="1.2 1"/>',
           symbol(14.5, 9, 0.105, mono=C["creme"])]
    top = F("sans").arc_path("FEITO EM CASA", 3.6, 25, 25, 18.6, -90, tracking=.2)
    lac.append(f'<path d="{top}" fill="{C["creme"]}"/>')
    lac.append(T("script", "com amor", 7.2, 25, 38.5, C["creme"], anchor="middle"))
    save("05-embalagens/adesivo-lacre-50mm.svg", svg(D, D, "".join(lac), unit="mm"), ("mm", 16))
    # adesivo selo 60 mm
    save("05-embalagens/adesivo-selo-60mm.svg", svg(60, 60, nested(B.seal("positivo"), 0, 0, 60, 60), unit="mm"), ("mm", 14))

    # --- tag de saquinho 50 x 90 mm (frente/verso)
    tw, th = 50, 90
    hole = circle_d(25, 8, 2.6)
    fr = [f'<path d="M4,0 H46 A4,4 0 0 1 50,4 V90 H0 V4 A4,4 0 0 1 4,0 Z {hole}" fill="{C["chocolate"]}" fill-rule="evenodd"/>',
          nested(B.lockup_vertical("negativo"), 1, 22, 48, 40.4),
          f'<path d="M0,79 H50 V90 H0 Z" fill="{C["amor"]}"/>',
          f'<path d="M3,76 H47" stroke="{C["creme"]}" stroke-width=".45" stroke-dasharray="1.4 1.1" stroke-linecap="round"/>',
          T("sans", "@FORNADADEAMOR", 3.3, 25, 86.2, C["creme"], anchor="middle", tracking=.14)]
    save("05-embalagens/tag-saquinho-frente.svg", svg(tw, th, "".join(fr), unit="mm"), ("mm", 12), "#FFFFFF")
    vs = [f'<path d="M4,0 H46 A4,4 0 0 1 50,4 V90 H0 V4 A4,4 0 0 1 4,0 Z {hole}" fill="{C["creme"]}" fill-rule="evenodd"/>',
          symbol(19, 14, 0.06), T("script", "Feito com amor para você", 4.6, 25, 33, C["amor"], anchor="middle")]
    y = 44
    for lbl in ("SABOR", "FABRICAÇÃO", "VALIDADE", "PESO"):
        vs.append(T("sans", lbl, 2.6, 5, y, C["caramelo"], tracking=.14))
        vs.append(f'<path d="M5,{y+5.5} H45" stroke="{C["farinha"]}" stroke-width=".4"/>')
        y += 9.5
    vs.append(T("sans", "CONTÉM GLÚTEN · CONTÉM LACTOSE", 2.3, 25, 85.5, C["chocolate"], anchor="middle", tracking=.06))
    save("05-embalagens/tag-saquinho-verso.svg", svg(tw, th, "".join(vs), unit="mm"), ("mm", 12), "#FFFFFF")

    # --- etiqueta de produto 100 x 60 mm
    ew, eh = 100, 60
    e = [f'<rect width="{ew}" height="{eh}" rx="4" fill="{C["creme"]}"/>',
         f'<rect x="0" y="0" width="34" height="{eh}" rx="4" fill="{C["chocolate"]}"/><rect x="30" y="0" width="4" height="{eh}" fill="{C["chocolate"]}"/>',
         symbol(5, 8, 0.12, roof=C["creme"], accent="#F0646E", glow=C["chocolate"]),
         T("display", "Fornada", 7.4, 17, 42, C["creme"], anchor="middle"),
         T("script", "de Amor", 6.2, 17, 49.5, "#F0646E", anchor="middle"),
         T("sans", "PRODUTO", 2.6, 40, 10, C["caramelo"], tracking=.16),
         T("display", "Cookie de chocolate", 6.6, 40, 19, C["chocolate"]),
         T("body", "Massa amanteigada com gotas de chocolate.", 2.7, 40, 25, C["cacau"])]
    y = 33
    for a_, b_ in (("PESO", "200 g"), ("FABRICAÇÃO", "__/__/__"), ("VALIDADE", "__/__/__")):
        e.append(T("sans", a_, 2.4, 40, y, C["caramelo"], tracking=.14))
        e.append(T("sans6", b_, 3.6, 66, y + .2, C["chocolate"]))
        e.append(f'<path d="M40,{y+2.4} H95" stroke="{C["farinha"]}" stroke-width=".35"/>')
        y += 7
    e.append(f'<rect x="40" y="52" width="55" height="5" rx="2.5" fill="{C["amor"]}"/>')
    e.append(T("sans", "CONTÉM GLÚTEN E LACTOSE", 2.4, 67.5, 55.4, C["creme"], anchor="middle", tracking=.1))
    save("05-embalagens/etiqueta-produto-100x60mm.svg", svg(ew, eh, "".join(e), unit="mm"), ("mm", 10), "#FFFFFF")

    # --- sacola kraft (mockup frontal)
    W, H = 900, 1100
    bag = [f'<rect width="{W}" height="{H}" fill="{C["creme"]}"/>',
           f'<ellipse cx="450" cy="1010" rx="300" ry="34" fill="#000" opacity=".1"/>',
           f'<path d="M330,330 C330,170 570,170 570,330" fill="none" stroke="#8C6646" stroke-width="16" stroke-linecap="round"/>',
           f'<path d="M190,300 H710 L740,1000 H160 Z" fill="{C["kraft"]}"/>',
           f'<path d="M190,300 H710 L712,350 H188 Z" fill="#B48C64"/>',
           f'<path d="M710,300 L740,1000 L700,1000 L690,350 Z" fill="#000" opacity=".06"/>',
           f'<circle cx="330" cy="330" r="9" fill="#8C6646"/><circle cx="570" cy="330" r="9" fill="#8C6646"/>']
    seal_mono = B.seal("mono-chocolate")
    bag.append(nested(seal_mono, 255, 450, 390, 390))
    bag.append(T("sans", "@FORNADADEAMOR", 22, 450, 920, C["chocolate"], anchor="middle", tracking=.2))
    save("05-embalagens/sacola-kraft-mockup.svg", svg(W, H, "".join(bag)), ("px", 1))

    # --- papel de seda / papel manteiga
    save("05-embalagens/papel-de-seda.svg", svg(500, 700, pattern_fill(500, 700, "ps", "#FFFFFF", muted=C["glace"], scale=.8), unit="mm"), ("mm", 2))


# ============================================================ 06 papelaria
def build_papelaria():
    w, h = 90, 50
    fr = [f'<rect width="{w}" height="{h}" fill="{C["creme"]}"/>',
          nested(B.lockup_horizontal("positivo"), 8, 13, 74, 29.3)]
    save("06-papelaria/cartao-visita-frente.svg", svg(w, h, "".join(fr), unit="mm"), ("mm", 12))
    vs = [f'<rect width="{w}" height="{h}" fill="{C["chocolate"]}"/>',
          f'<g transform="translate(0,0)">{awning(0, 0, w, 9, 5)}</g>',
          symbol(64, 14, 0.12, roof=C["creme"], accent="#F0646E", glow=C["chocolate"]),
          T("script", "Seu Nome", 8, 8, 21, "#F0646E"),
          T("sans", "CONFEITEIRA", 2.7, 8, 26, C["queijo"], tracking=.2)]
    y = 34
    for ic, txt in (("mensagem", "(00) 00000-0000 · encomendas"), ("coracao", "@fornadadeamor"), ("casa", "Sua cidade · retirada e entrega")):
        vs.append(f'<g transform="translate(8,{y-3.4}) scale(.09)">{icon(ic, C["creme"], C["queijo"])}</g>')
        vs.append(T("body", txt, 3, 14, y, C["creme"]))
        y += 5.2
    save("06-papelaria/cartao-visita-verso.svg", svg(w, h, "".join(vs), unit="mm"), ("mm", 12))

    # cartão de agradecimento 100 x 150
    w, h = 100, 150
    b = [f'<rect width="{w}" height="{h}" fill="{C["creme"]}"/>',
         f'<clipPath id="ty"><rect width="{w}" height="40"/></clipPath><g clip-path="url(#ty)">{pattern_fill(w, 40, "typ", scale=.22)}</g>',
         f'<path d="M0,40 H{w}" stroke="{C["amor"]}" stroke-width="1.2"/>',
         T("script", "Obrigada!", 17, 50, 66, C["amor"], anchor="middle"),
         T("serif", "por levar um pedacinho", 6, 50, 80, C["chocolate"], anchor="middle"),
         T("serif", "do nosso amor pra casa.", 6, 50, 88, C["chocolate"], anchor="middle"),
         T("hand", "Bom apetite e volte sempre ♥".replace(" ♥", ""), 6.6, 50, 102, C["cacau"], anchor="middle"),
         f'<path d="{heart_d(50, 112, 5)}" fill="{C["amor"]}"/>',
         T("body", "Gostou? Marque a gente nas fotos", 3.6, 50, 125, C["cacau"], anchor="middle"),
         T("sans", "@FORNADADEAMOR", 4.4, 50, 132, C["chocolate"], anchor="middle", tracking=.18),
         symbol(44, 137, 0.06)]
    save("06-papelaria/cartao-agradecimento-10x15.svg", svg(w, h, "".join(b), unit="mm"), ("mm", 8))

    # cardápio A5 (148 x 210)
    w, h = 148, 210
    b = [f'<rect width="{w}" height="{h}" fill="{C["creme"]}"/>',
         f'<rect width="{w}" height="44" fill="{C["chocolate"]}"/>',
         f'<g transform="translate(0,44)">{awning(0, 0, w, 12, 7)}</g>',
         nested(B.lockup_horizontal("negativo"), 22, 7, 104, 41)]
    def section(title, y, items, ill):
        out = [illus(ill, 18, y - 3, .13), T("display", title, 10, 28, y, C["chocolate"]),
               f'<path d="M28,{y+3} H136" stroke="{C["amor"]}" stroke-width=".5"/>']
        yy = y + 12
        for name, desc, price in items:
            out.append(T("sans6", name, 4.6, 14, yy, C["chocolate"]))
            nw = F("sans6").width(name, 4.6)
            out.append(f'<path d="M{14+nw+2},{yy} H{134-F("sans").width(price, 4.6)-2}" stroke="{C["kraft"]}" stroke-width=".45" stroke-dasharray=".5 1.4" stroke-linecap="round"/>')
            out.append(T("sans", price, 4.6, 134, yy, C["amor"], anchor="end"))
            out.append(T("body", desc, 3.3, 14, yy + 4.8, C["cacau"]))
            yy += 13
        return "".join(out), yy
    s1, y = section("Doces", 70, [("Cookie com gotas de chocolate", "Crocante por fora, macio por dentro · unidade ou caixa", "R$ 0,00"),
                                  ("Rosquinha amanteigada com goiabada", "Polvilhada com açúcar · pacote 200 g", "R$ 0,00"),
                                  ("Caixa mista de biscoitos", "Seleção da fornada da semana · 20 × 20 cm", "R$ 0,00")], "cookie")
    s2, y = section("Salgados", y + 8, [("Pão de queijo", "Congelado ou assado na hora · pacote com 20", "R$ 0,00"),
                                        ("Palito de queijo com ervas", "Massa folhada com orégano · pacote 200 g", "R$ 0,00")], "paodequeijo")
    b += [s1, s2]
    b.append(f'<rect x="10" y="{h-30}" width="{w-20}" height="20" rx="10" fill="{C["amor"]}"/>')
    b.append(T("sans", "ENCOMENDAS: (00) 00000-0000", 4.4, w / 2, h - 21.5, C["creme"], anchor="middle", tracking=.12))
    b.append(T("body", "Pedidos com 48 h de antecedência · @fornadadeamor", 3.3, w / 2, h - 15.5, C["creme"], anchor="middle"))
    save("06-papelaria/cardapio-a5.svg", svg(w, h, "".join(b), unit="mm"), ("mm", 7))


# ============================================================ 07 redes sociais
def build_social():
    # avatares
    a1 = [f'<rect width="1080" height="1080" fill="{C["creme"]}"/>', symbol(240, 220, 3.0)]
    save("07-redes-sociais/avatar-simbolo.svg", svg(1080, 1080, "".join(a1)), ("px", 1))
    a2 = [f'<rect width="1080" height="1080" fill="{C["amor"]}"/>', nested(B.seal("positivo"), 90, 90, 900, 900)]
    save("07-redes-sociais/avatar-selo.svg", svg(1080, 1080, "".join(a2)), ("px", 1))

    # post feed 1080x1350
    W, H = 1080, 1350
    b = [f'<rect width="{W}" height="{H}" fill="{C["creme"]}"/>',
         f'<clipPath id="pf"><rect width="{W}" height="{H}"/></clipPath>',
         f'<circle cx="{W/2}" cy="640" r="390" fill="{C["glace"]}"/>',
         illus("cookie", 400, 600, 4.6, -10), illus("paodequeijo", 720, 760, 3.0, 8), illus("coracao", 760, 410, 1.1, 14),
         T("sans", "SAIU DO FORNO", 34, W / 2, 150, C["caramelo"], anchor="middle", tracking=.24),
         T("display", "Fornada de hoje", 104, W / 2, 260, C["chocolate"], anchor="middle"),
         f'<rect x="140" y="1060" width="800" height="110" rx="55" fill="{C["amor"]}"/>',
         T("sans", "ENCOMENDE PELO DIRECT", 40, W / 2, 1130, C["creme"], anchor="middle", tracking=.14),
         nested(B.lockup_horizontal("positivo"), 380, 1205, 320, 127)]
    save("07-redes-sociais/post-feed-1080x1350.svg", svg(W, H, "".join(b)), ("px", .75))

    # post cardápio/preço 1080x1080
    W = H = 1080
    b = [f'<rect width="{W}" height="{H}" fill="{C["chocolate"]}"/>',
         awning(0, 0, W, 12, 110),
         f'<rect x="90" y="220" width="900" height="760" rx="40" fill="{C["creme"]}"/>',
         illus("rosquinha", 540, 440, 2.6),
         T("script", "Novidade!", 90, 540, 690, C["amor"], anchor="middle"),
         T("display", "Rosquinha com goiabada", 62, 540, 790, C["chocolate"], anchor="middle"),
         T("sans6", "Pacote 200 g · R$ 0,00", 40, 540, 860, C["cacau"], anchor="middle"),
         symbol(500, 900, 0.4)]
    save("07-redes-sociais/post-produto-1080.svg", svg(W, H, "".join(b)), ("px", .75))

    # story 1080x1920
    W, H = 1080, 1920
    b = [pattern_fill(W, H, "stp", scale=1.3),
         f'<rect x="90" y="300" width="900" height="1320" rx="50" fill="{C["creme"]}"/>',
         nested(B.lockup_vertical("positivo"), 260, 340, 560, 472),
         T("sans", "CARDÁPIO DA SEMANA", 40, 540, 900, C["amor"], anchor="middle", tracking=.2)]
    y = 1000
    for ill, nm in (("cookie", "Cookie com gotas"), ("rosquinha", "Rosquinha com goiabada"), ("paodequeijo", "Pão de queijo"), ("palito", "Palito de queijo")):
        b.append(illus(ill, 220, y + 30, .8))
        b.append(T("serif", nm, 52, 300, y + 50, C["chocolate"]))
        y += 130
    b.append(f'<rect x="190" y="1650" width="700" height="120" rx="60" fill="{C["amor"]}"/>')
    b.append(T("sans", "FAÇA SEU PEDIDO", 44, 540, 1726, C["creme"], anchor="middle", tracking=.16))
    save("07-redes-sociais/story-1080x1920.svg", svg(W, H, "".join(b)), ("px", .5))

    # capas de destaque
    for k, label in (("cookie", "Cardápio"), ("encomenda", "Encomendas"), ("estrela", "Clientes"), ("forno", "Bastidores"), ("sacola", "Entrega")):
        d = [f'<rect width="1080" height="1080" fill="{C["creme"]}"/>', f'<circle cx="540" cy="540" r="430" fill="{C["amor"]}"/>',
             f'<g transform="translate(300,300) scale(10)">{icon(k, C["creme"], C["queijo"])}</g>']
        slug = label.lower().replace("á", "a")
        save(f"07-redes-sociais/destaques/destaque-{slug}.svg", svg(1080, 1080, "".join(d)), ("px", .5))


if __name__ == "__main__":
    build_logo(); build_cores(); build_tipo(); build_grafismos(); build_embalagens(); build_papelaria(); build_social()
    json.dump(JOBS, open(os.path.join(OUT, "_jobs.json"), "w"))
    print(len(JOBS), "PNGs a renderizar")
    # contrastes para o manual
    for a, b_ in (("chocolate", "creme"), ("amor", "creme"), ("caramelo", "creme"), ("cacau", "creme"), ("creme", "amor"), ("queijo", "chocolate")):
        print(a, b_, round(contrast(C[a], C[b_]), 2))
