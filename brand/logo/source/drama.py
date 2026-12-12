"""Round two: dramatic black swan marks. 200x200 viewBox each."""
import math

GOLD = "#C9A96E"
BLACK = "#010101"
CRIMSON = "#B0182B"


def grad(id_):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#F6E7BE"/><stop offset=".35" stop-color="#C9A96E"/>'
            '<stop offset=".65" stop-color="#8E6C36"/><stop offset="1" stop-color="#E9D39F"/></linearGradient>')


def blade(x, y, ang, L, w, bend=0.0):
    """Curved pointed feather from (x,y), direction ang (deg, screen), length L, half-width w.
    bend > 0 curves the tip clockwise."""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)

    def P(u, v):
        return f"{x + u * ca - v * sa:.1f},{y + u * sa + v * ca:.1f}"
    b = bend * L
    return (f"M{P(0, 0)} Q{P(L * .45, -w * 2 + b * .6)} {P(L, b)} "
            f"Q{P(L * .55, w * 2 + b * .3)} {P(0, 0)} Z")


def fan(x, y, a0, a1, n, Ls, w, bend, side=1):
    out = []
    for i in range(n):
        t = i / (n - 1)
        ang = a0 + (a1 - a0) * t
        L = Ls[0] + (Ls[1] - Ls[0]) * math.sin(math.pi * (0.35 + 0.65 * t)) if len(Ls) == 2 else Ls[i]
        out.append(blade(x, y, ang, L, w, bend * side))
    return out


# Slim swan head + neck, facing left, beak tip near (0,0)-ish local; drawn in 200 space
NECK = ("M60,58 L73,47 C78,40 90,39 94,47 C99,57 94,70 89,82 "
        "C82,99 86,116 104,126 L80,134 C72,120 70,100 76,85 "
        "C80,74 86,66 84,60 C81,56 72,58 64,60 Z")
BEAK = "M60,58 L72,48 L75,57 Z"


def unfurled(uid="u"):
    g = f"g{uid}"
    s = [f"<defs>{grad(g)}</defs>"]
    for side in (-1, 1):
        cx = 100 + side * 8
        # primaries: angles measured from straight up, swept outward
        for i in range(8):
            t = i / 7
            up = 8 + 62 * t            # degrees away from vertical
            ang = -90 + side * up
            L = 88 - 40 * t
            s.append(f'<path d="{blade(cx, 120, ang, L, 6, 0.16 * side)}" fill="url(#{g})" stroke="{BLACK}" stroke-width="1.3"/>')
        for i in range(6):
            t = i / 5
            ang = -90 + side * (14 + 60 * t)
            L = 50 - 18 * t
            s.append(f'<path d="{blade(cx, 122, ang, L, 5.5, 0.14 * side)}" fill="{BLACK}" stroke="{GOLD}" stroke-width="1"/>')
    for i, ang in enumerate([118, 104, 90, 76, 62]):
        s.append(f'<path d="{blade(100, 150, ang, 30 - abs(i - 2) * 4, 4.2)}" fill="url(#{g})" stroke="{BLACK}" stroke-width="1.1"/>')
    s.append(f'<path d="M100,110 C114,114 120,132 114,148 C110,158 90,158 86,148 C80,132 86,114 100,110 Z" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.4"/>')
    for i in range(3):
        y = 126 + i * 9
        s.append(f'<path d="M{90 + i},{y} q5,5 10,0 q5,5 10,0" fill="none" stroke="url(#{g})" stroke-width=".8" opacity=".7"/>')
    s.append(f'<g transform="translate(100,0) scale(.92) translate(-100,-4) translate(10,-10)"><path d="{NECK}" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.5" stroke-linejoin="round"/>'
             f'<path d="{BEAK}" fill="{CRIMSON}"/><circle cx="80" cy="50" r="2.1" fill="{CRIMSON}" stroke="{GOLD}" stroke-width=".8"/></g>')
    # three-point crown above head
    s.append(f'<path d="M82,26 L86,16 L90,24 L94,12 L98,24 L102,16 L106,26 Z" fill="url(#{g})"/>')
    return "\n".join(s)


def portrait(uid="p"):
    g = f"g{uid}"
    s = [f"<defs>{grad(g)}</defs>"]
    # sunburst halo
    s.append(f'<clipPath id="c{uid}"><circle cx="112" cy="92" r="58"/></clipPath>')
    for i in range(36):
        a = i * 10
        L = 84 if i % 2 == 0 else 70
        s.append(f'<path d="{blade(112, 92, a, L, 1.6 if i % 2 == 0 else 1.1)}" fill="url(#{g})" opacity="{0.95 if i % 2 == 0 else 0.55}"/>')
    s.append(f'<circle cx="112" cy="92" r="58" fill="{BLACK}"/>')
    s.append(f'<g clip-path="url(#c{uid})">')
    # ruffled plumage collar: curled blades, black with gold edge
    for i, ang in enumerate(range(-178, 2, 12)):
        L = 34 + (i % 3) * 7
        s.append(f'<path d="{blade(112, 150, ang, L, 6.5, 0.28)}" fill="{BLACK}" stroke="url(#{g})" stroke-width="1.3"/>')
    # big head & neck profile
    neck = ("M52,74 L74,58 C82,46 102,44 110,58 C118,74 108,96 100,116 "
            "C92,136 98,152 118,166 L80,172 C72,150 72,128 82,108 "
            "C88,96 96,86 94,79 C90,72 78,74 64,78 Z")
    s.append(f'<path d="{neck}" fill="{BLACK}" stroke="url(#{g})" stroke-width="2" stroke-linejoin="round"/>')
    # beak: crimson with pale band near tip
    s.append(f'<path d="M52,74 L72,59 L77,73 Z" fill="{CRIMSON}"/>')
    s.append(f'<path d="M58,70 L64,65 L66,71 Z" fill="#F1E6CF"/>')
    # crimson eye with gold ring
    s.append(f'<circle cx="92" cy="62" r="4" fill="{CRIMSON}" stroke="url(#{g})" stroke-width="1.2"/><circle cx="92" cy="62" r="1.3" fill="{BLACK}"/>')
    # fine feather hatch on neck
    for i in range(6):
        y = 92 + i * 12
        s.append(f'<path d="M{86 + i * 0.5:.1f},{y} q6,-4 12,-2" fill="none" stroke="url(#{g})" stroke-width=".8" opacity=".6"/>')
    s.append('</g>')
    s.append(f'<circle cx="112" cy="92" r="58" fill="none" stroke="url(#{g})" stroke-width="2.2"/>')
    return "\n".join(s)


def lake(uid="l"):
    """Two black swans mirrored, necks forming a heart, wings raised as blade fans, reflection."""
    g = f"g{uid}"
    s = [f"<defs>{grad(g)}<linearGradient id='f{uid}' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='#fff' stop-opacity='.5'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>"
         f"<mask id='m{uid}'><rect x='0' y='150' width='200' height='50' fill='url(#f{uid})'/></mask></defs>"]
    one = []
    # wing fan (behind), right swan
    for i, ang in enumerate([-100, -88, -76, -64, -52, -40, -28]):
        L = [52, 60, 64, 62, 56, 46, 36][i]
        one.append(f'<path d="{blade(128, 132, ang, L, 5, 0.14)}" fill="url(#{g})" stroke="{BLACK}" stroke-width="1.2"/>')
    # body
    one.append(f'<path d="M104,128 C120,118 150,116 176,126 C168,134 166,136 160,138 C170,140 178,138 184,136 '
               f'C176,150 150,156 128,156 C112,156 104,150 102,140 Z" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.3"/>')
    # neck curving inward to form half heart: from body front (104,132) up and out to head meeting at center
    one.append(f'<path d="M102,138 C92,120 128,104 128,78 C128,58 112,48 104,56 L100,62 L106,64 '
               f'C112,60 118,66 118,78 C118,100 86,116 96,140 Z" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.3" stroke-linejoin="round"/>')
    one.append(f'<path d="M104,56 L99,62 L105,64 Z" fill="{CRIMSON}"/>')
    one.append(f'<circle cx="112" cy="57" r="1.6" fill="{CRIMSON}"/>')
    pair = "\n".join(one) + f'\n<g transform="translate(200,0) scale(-1,1)">' + "\n".join(one) + "</g>"
    s.append(f'<circle cx="100" cy="92" r="70" fill="none" stroke="url(#{g})" stroke-width="1.2" opacity=".8"/>')
    s.append(f'<g>{pair}</g>')
    s.append(f'<path d="M24,157 H176" stroke="url(#{g})" stroke-width="1"/>')
    s.append(f'<g mask="url(#m{uid})"><g transform="translate(0,314) scale(1,-1)">{pair}</g></g>')
    return "\n".join(s)


def train(uid="t"):
    """Swan in profile whose wing sweeps back into a long couture train of feathers."""
    g = f"g{uid}"
    s = [f"<defs>{grad(g)}</defs>"]
    # train: blades along a sweeping curve from back of swan to bottom-right, decreasing size
    pts = []
    for i in range(22):
        t = i / 21
        x = 132 + 46 * t
        y = 126 - 78 * math.sin(math.pi * t) * (1 - .25 * t) + 30 * t * t
        ang = -95 + 150 * t
        L = 58 * (1 - 0.5 * t)
        pts.append(f'<path d="{blade(x, y, ang, L, 5.5 * (1 - .4 * t), 0.22)}" fill="url(#{g})" stroke="{BLACK}" stroke-width="1.1" opacity="{1 - .35 * t:.2f}"/>')
    s += pts[::-1]
    # black covert feathers over wing root
    for i, ang in enumerate([-60, -40, -20, 0, 20]):
        s.append(f'<path d="{blade(126, 128, ang, 36 - i * 3, 5, 0.2)}" fill="{BLACK}" stroke="{GOLD}" stroke-width="1"/>')
    body = ("M78,140 C78,124 92,116 110,118 C130,120 150,130 156,142 C140,156 104,160 88,156 C80,152 78,146 78,140 Z")
    s.append(f'<path d="{body}" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.3"/>')
    s.append(f'<g transform="translate(-2,8)"><path d="{NECK}" fill="{BLACK}" stroke="{GOLD}" stroke-width="1.3" stroke-linejoin="round"/>'
             f'<path d="{BEAK}" fill="{CRIMSON}"/><circle cx="80" cy="50" r="2" fill="{CRIMSON}"/></g>')
    s.append(f'<path d="M30,166 C70,160 130,172 186,164" fill="none" stroke="url(#{g})" stroke-width="1"/>')
    return "\n".join(s)


CONCEPTS = [
    ("unfurled", "Unfurled", "A heraldic black swan with both wings thrown open in metallic gold blades.",
     "The crest option. Symmetrical, regal and loud, like a couture house seal. Reads best large: signage, boxes, the site header.", unfurled),
    ("portrait", "Odile", "The swan's head against a gold sunburst, ruffled plumage at the throat, crimson eye.",
     "The stage-light option. A portrait, not a pictogram: sharp, a little dangerous, very bridal-campaign.", portrait),
    ("lake", "Swan Lake", "Two black swans whose necks form a heart, wings raised, mirrored in still water.",
     "The romance option for a bridal label. The mirrored necks also read as an M. Most detailed of the four.", lake),
    ("train", "The Train", "One swan whose wing sweeps back into a long couture train of gold feathers.",
     "The fashion option. Ties the swan to the garment itself: a feather train like a bridal lehenga or gown.", train),
]


def svg(inner, size=None, bg=None):
    sz = f' width="{size}" height="{size}"' if size else ""
    b = f'<rect width="200" height="200" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"{sz}>{b}{inner}</svg>'
