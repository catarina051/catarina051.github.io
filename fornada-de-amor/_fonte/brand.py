"""Fornada de Amor — núcleo da identidade: cores, texto em curvas, símbolo e assinaturas."""
import math, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = os.environ.get("FDA_FONTS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes-estaticas"))

# ---------------------------------------------------------------- cores
C = {
    "chocolate": "#3B1F14",   # Chocolate Forno — primária
    "amor":      "#C42D3A",   # Vermelho Amor — primária
    "creme":     "#FBF1E3",   # Creme Massa — fundo
    "caramelo":  "#B8682E",   # Caramelo Casquinha — secundária
    "queijo":    "#EDB247",   # Dourado Queijo — secundária
    "glace":     "#F5CFC8",   # Rosa Glacê — apoio
    "cacau":     "#7A5240",   # Cacau — texto secundário
    "farinha":   "#EADBC8",   # Farinha — linhas/divisores
    "kraft":     "#C9A27A",   # Kraft — suporte de embalagem
    "branco":    "#FFFFFF",
}

# ---------------------------------------------------------------- texto em curvas
class Font:
    _cache = {}
    def __init__(self, file):
        path = os.path.join(FONT_DIR, file)
        self.tt = TTFont(path)
        blob = hb.Blob.from_file_path(path)
        self.hbfont = hb.Font(hb.Face(blob))
        self.upem = self.tt["head"].unitsPerEm
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()

    @classmethod
    def get(cls, file):
        if file not in cls._cache:
            cls._cache[file] = Font(file)
        return cls._cache[file]

    def shape(self, text, features=None):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, features or {"kern": True, "liga": True})
        r = [(self.order[i.codepoint], p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]
        if any(n == ".notdef" for n, *_ in r):
            raise ValueError(f"glifo ausente em {text!r}")
        return r

    def width(self, text, size, tracking=0):
        g = self.shape(text)
        s = size / self.upem
        return sum(a for _, a, _, _ in g) * s + tracking * size * (len(g) - 1)

    def glyph_d(self, name, size, x, y, angle=0):
        s = size / self.upem
        pen = SVGPathPen(self.gs)
        ca, sa = math.cos(angle), math.sin(angle)
        # font y-up -> svg y-down, escala, rotação e posição
        self.gs[name].draw(TransformPen(pen, (s * ca, s * sa, s * sa, -s * ca, x, y)))
        return pen.getCommands()

    def path(self, text, size, x, y, anchor="start", tracking=0):
        """Retorna (d, largura). anchor: start|middle|end. tracking em em."""
        w = self.width(text, size, tracking)
        x0 = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
        s = size / self.upem
        ds, cx = [], x0
        for name, adv, xo, yo in self.shape(text):
            pen = SVGPathPen(self.gs)
            self.gs[name].draw(TransformPen(pen, (s, 0, 0, -s, cx + xo * s, y - yo * s)))
            ds.append(pen.getCommands())
            cx += adv * s + tracking * size
        return " ".join(d for d in ds if d), w

    def arc_path(self, text, size, cx, cy, r, center_deg=-90, tracking=0, inside=False):
        """Texto em arco centrado no ângulo center_deg (graus, 0 = direita, -90 = topo).
        inside=False: leitura por fora no topo; inside=True: leitura na base (de baixo)."""
        s = size / self.upem
        glyphs = self.shape(text)
        advs = [a * s + tracking * size for _, a, _, _ in glyphs]
        total = sum(advs) - tracking * size
        ds = []
        if not inside:
            ang = math.radians(center_deg) - (total / r) / 2
            for (name, adv, xo, yo), a in zip(glyphs, advs):
                gw = adv * s
                mid = ang + (gw / 2) / r
                px, py = cx + r * math.cos(mid), cy + r * math.sin(mid)
                rot = mid + math.pi / 2
                ca, sa = math.cos(rot), math.sin(rot)
                ox, oy = -gw / 2, 0  # baseline no raio
                tx = px + ox * ca - oy * sa
                ty = py + ox * sa + oy * ca
                pen = SVGPathPen(self.gs)
                self.gs[name].draw(TransformPen(pen, (s * ca, s * sa, s * sa, -s * ca, tx, ty)))
                ds.append(pen.getCommands())
                ang += a / r
        else:
            ang = math.radians(center_deg) + (total / r) / 2
            for (name, adv, xo, yo), a in zip(glyphs, advs):
                gw = adv * s
                mid = ang - (gw / 2) / r
                px, py = cx + r * math.cos(mid), cy + r * math.sin(mid)
                rot = mid - math.pi / 2
                ca, sa = math.cos(rot), math.sin(rot)
                ox = -gw / 2
                tx, ty = px + ox * ca, py + ox * sa
                pen = SVGPathPen(self.gs)
                self.gs[name].draw(TransformPen(pen, (s * ca, s * sa, s * sa, -s * ca, tx, ty)))
                ds.append(pen.getCommands())
                ang -= a / r
        return " ".join(d for d in ds if d)


def F(key):
    return Font.get({
        "display": "Fraunces-800.ttf",
        "serif": "Fraunces-600.ttf",
        "script": "DancingScript-700.ttf",
        "sans": "Nunito-800.ttf",
        "sans6": "Nunito-600.ttf",
        "body": "Nunito-400.ttf",
        "hand": "Caveat-700.ttf",
    }[key])


# ---------------------------------------------------------------- formas
def heart_d(cx, cy, w):
    """Coração simétrico, largura w, centro visual (cx, cy)."""
    h = w * 0.9
    t = cy - h * 0.40
    b = cy + h * 0.55
    l, r = cx - w / 2, cx + w / 2
    return (f"M{cx:.2f},{b:.2f} "
            f"C{cx - w*0.18:.2f},{b - h*0.18:.2f} {l:.2f},{cy + h*0.05:.2f} {l:.2f},{cy - h*0.12:.2f} "
            f"C{l:.2f},{t - h*0.02:.2f} {cx - w*0.36:.2f},{t - h*0.12:.2f} {cx - w*0.24:.2f},{t - h*0.12:.2f} "
            f"C{cx - w*0.10:.2f},{t - h*0.12:.2f} {cx:.2f},{t:.2f} {cx:.2f},{t + h*0.08:.2f} "
            f"C{cx:.2f},{t:.2f} {cx + w*0.10:.2f},{t - h*0.12:.2f} {cx + w*0.24:.2f},{t - h*0.12:.2f} "
            f"C{cx + w*0.36:.2f},{t - h*0.12:.2f} {r:.2f},{t - h*0.02:.2f} {r:.2f},{cy - h*0.12:.2f} "
            f"C{r:.2f},{cy + h*0.05:.2f} {cx + w*0.18:.2f},{b - h*0.18:.2f} {cx:.2f},{b:.2f} Z")


def scallop_d(cx, cy, r, n=28, depth=0.045):
    """Círculo recortado (forminha de doce / borda de biscoito)."""
    pts = []
    steps = n * 12
    for i in range(steps + 1):
        a = 2 * math.pi * i / steps
        rr = r * (1 - depth + depth * abs(math.cos(n * a / 2)) ** 0.6)
        pts.append(f"{cx + rr*math.cos(a):.2f},{cy + rr*math.sin(a):.2f}")
    return "M" + " L".join(pts) + " Z"


def symbol(x=0, y=0, s=1, roof=None, accent=None, oven=None, glow=None, mono=None):
    """Símbolo 'Casinha-Forno': telhado + chaminé cujo vapor vira coração + boca de forno com coração.
    Caixa 200x200. Cores: roof (telhado/forno), accent (vapor), glow (coração no forno)."""
    roof = mono or roof or C["chocolate"]
    oven = mono or oven or roof
    accent = mono or accent or C["amor"]
    glow = glow or C["creme"]
    sw = 15
    g = [f'<g transform="translate({x},{y}) scale({s})">']
    # chaminé (atrás do telhado)
    g.append(f'<path d="M129,40 h20 a3,3 0 0 1 3,3 v38 l-26,-22 v-16 a3,3 0 0 1 3,-3 z" fill="{roof}"/>')
    # telhado
    g.append(f'<path d="M24,102 L100,38 L176,102" fill="none" stroke="{roof}" stroke-width="{sw}" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    # vapor que vira coração
    g.append(f'<path d="M139,33 C129,24 149,17 140,6" fill="none" stroke="{accent}" stroke-width="7" stroke-linecap="round"/>')
    g.append(f'<path d="{heart_d(162, 13, 26)}" fill="{accent}"/>')
    # boca do forno (arco) com coração vazado — funciona em qualquer fundo
    hd = heart_d(100, 140, 36)
    g.append(f'<path d="M52,170 V140 A48,48 0 0 1 148,140 V170 Z {hd}" fill="{oven}" fill-rule="evenodd"/>')
    if not mono:
        g.append(f'<path d="{hd}" fill="{accent}"/>')
    # bancada
    g.append(f'<rect x="38" y="176" width="124" height="11" rx="5.5" fill="{roof}"/>')
    g.append('</g>')
    return "".join(g)


def svg(w, h, body, bg=None, title="Fornada de Amor", unit=""):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}{unit}" height="{h}{unit}">'
            f'<title>{title}</title>{bgr}{body}</svg>')


# ---------------------------------------------------------------- assinaturas
def wordmark(cx, top, scale=1, main=None, script=None, heart=True, anchor="middle"):
    """'Fornada' (Fraunces) + 'de Amor' (Dancing Script) sobreposto à direita. Retorna (svg, w, h)."""
    main = main or C["chocolate"]; script = script or C["amor"]
    fsz, ssz = 120 * scale, 92 * scale
    d1, w1 = F("display").path("Fornada", fsz, 0, 0)
    d2, w2 = F("script").path("de Amor", ssz, 0, 0)
    base1 = top + fsz * 0.78
    base2 = base1 + ssz * 0.78
    x1 = cx - w1 / 2 if anchor == "middle" else cx
    x2 = x1 + w1 - w2 - (18 if heart else 0) * scale
    out = [f'<path transform="translate({x1:.2f},{base1:.2f})" d="{d1}" fill="{main}"/>',
           f'<path transform="translate({x2:.2f},{base2:.2f})" d="{d2}" fill="{script}"/>']
    if heart:
        out.append(f'<path d="{heart_d(x1 + w1 - 4*scale, base2 - ssz*0.40, 26*scale)}" fill="{script}"/>')
    return "".join(out), w1, (base2 - top) + ssz * 0.25


def tagline(cx, y, size, color, text="DOCES & SALGADOS CASEIROS", tracking=0.18, rule=True):
    d, w = F("sans").path(text, size, cx, y, anchor="middle", tracking=tracking)
    out = f'<path d="{d}" fill="{color}"/>'
    if rule:
        gap, ln = size * 0.9, size * 2.2
        yy = y - size * 0.36
        out += (f'<path d="M{cx - w/2 - gap - ln:.1f},{yy:.1f} h{ln:.1f} M{cx + w/2 + gap:.1f},{yy:.1f} h{ln:.1f}" '
                f'stroke="{color}" stroke-width="{size*0.12:.2f}" stroke-linecap="round"/>')
    return out


def lockup_vertical(theme="positivo"):
    t = THEMES[theme]
    W, H = 760, 568
    body = symbol(280, 36, 1.0, roof=t["main"], accent=t["accent"], glow=t["bg"] or C["creme"], mono=t.get("mono"))
    wm, w, h = wordmark(W / 2, 252, 1.0, main=t["main"], script=t["accent"])
    body += wm
    body += tagline(W / 2, 252 + h + 52, 27, t["sub"])
    return svg(W, H, body, bg=t["bg"])


def lockup_horizontal(theme="positivo"):
    t = THEMES[theme]
    W, H = 960, 380
    body = symbol(40, 50, 1.35, roof=t["main"], accent=t["accent"], glow=t["bg"] or C["creme"], mono=t.get("mono"))
    wm, w, h = wordmark(345, 40, 1.18, main=t["main"], script=t["accent"], anchor="start")
    body += wm
    d, tw = F("sans").path("DOCES & SALGADOS CASEIROS", 25, 349, 40 + h + 46, tracking=0.2)
    body += f'<path d="{d}" fill="{t["sub"]}"/>'
    return svg(W, H, body, bg=t["bg"])


def seal(theme="positivo", size=800, ring_text="DOCES & SALGADOS  •  FEITOS EM CASA  •  ",
         bottom_text="COM MUITO CARINHO"):
    t = THEMES[theme]
    cx = cy = size / 2
    k = size / 800
    mono = t.get("mono") and not t["bg"]
    face = t["bg"] or C["creme"]
    edge = t["main"]
    r0 = 352 * k
    hole = f" M{cx - r0},{cy} a{r0},{r0} 0 1,0 {2*r0},0 a{r0},{r0} 0 1,0 {-2*r0},0 Z"
    body = [f'<path d="{scallop_d(cx, cy, 394*k, n=26, depth=0.07)}{hole}" fill="{edge}" fill-rule="evenodd"/>',
            "" if mono else f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="{face}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{338*k}" fill="none" stroke="{t["sub"]}" stroke-width="{3*k}" stroke-dasharray="{10*k} {9*k}"/>',
            ]
    top = F("sans").arc_path("DOCES & SALGADOS", 34 * k, cx, cy, 276 * k, -90, tracking=0.22)
    bot = F("sans").arc_path("FEITOS EM CASA", 34 * k, cx, cy, 300 * k, 90, tracking=0.22, inside=True)
    body.append(f'<path d="{top}" fill="{t["main"]}"/><path d="{bot}" fill="{t["main"]}"/>')
    for a in (180, 0):
        hx, hy = cx + 287 * k * math.cos(math.radians(a)), cy + 287 * k * math.sin(math.radians(a))
        body.append(f'<path d="{heart_d(hx, hy, 26*k)}" fill="{t["accent"]}"/>')
    body.append(symbol(cx - 68 * k, 150 * k, 0.68 * k, roof=t["main"], accent=t["accent"], glow=face, mono=t.get("mono")))
    wm, w, h = wordmark(cx, 302 * k, 0.86 * k, main=t["main"], script=t["accent"])
    body.append(wm)
    d, _ = F("hand").path("com muito carinho", 42 * k, cx, 556 * k, anchor="middle")
    body.append(f'<path d="{d}" fill="{t["sub"]}"/>')
    return svg(size, size, "".join(body))


THEMES = {
    "positivo":  {"bg": None,          "main": C["chocolate"], "accent": C["amor"],  "sub": C["caramelo"]},
    "creme":     {"bg": C["creme"],    "main": C["chocolate"], "accent": C["amor"],  "sub": C["caramelo"]},
    "negativo":  {"bg": C["chocolate"],"main": C["creme"],     "accent": "#F0646E",  "sub": C["queijo"]},
    "vermelho":  {"bg": C["amor"],     "main": C["creme"],     "accent": C["creme"], "sub": C["glace"], "mono": C["creme"]},
    "mono-chocolate": {"bg": None,     "main": C["chocolate"], "accent": C["chocolate"], "sub": C["chocolate"], "mono": C["chocolate"]},
    "mono-branco":    {"bg": None,     "main": "#FFFFFF", "accent": "#FFFFFF", "sub": "#FFFFFF", "mono": "#FFFFFF"},
}
