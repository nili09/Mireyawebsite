GOLD = "#C9A96E"
BLACK = "#010101"
CRIMSON = "#A3202E"

# Swimming swan silhouette facing left, 200x200 space
SWAN = ("M47,62 L60,50 C64,44 74,42 79,49 C84,58 80,70 76,82 "
        "C70,100 76,116 98,121 C120,111 150,104 177,108 C171,114 166,117 162,119 "
        "C174,120 184,118 192,113 C184,136 154,150 120,150 C92,150 66,144 62,130 "
        "C58,118 58,100 63,86 C67,74 71,66 70,59 C67,56 59,58 51,63 Z")


def eclipse():
    return f'''<circle cx="100" cy="100" r="78" fill="{GOLD}"/>
<clipPath id="ec"><circle cx="100" cy="100" r="78"/></clipPath>
<g clip-path="url(#ec)"><g transform="translate(104,106) scale(0.86) translate(-120,-100)"><path d="{SWAN}" fill="{BLACK}"/></g></g>
<circle cx="100" cy="100" r="90" fill="none" stroke="{GOLD}" stroke-width="1.5"/>
'''


def sline():
    # single continuous line: water ripple -> body -> neck S -> head -> beak
    d = ("M30,150 C60,150 70,150 78,148 "
         "C62,140 60,118 72,100 C84,82 96,72 92,56 "
         "C88,42 72,40 64,50 L50,60 L66,56 "
         "C72,54 78,58 78,64 "
         "M78,148 C112,152 152,144 178,112 C158,122 136,122 118,114 "
         "C138,110 156,100 166,84")
    return f'''<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="76" cy="52" r="2.4" fill="{GOLD}"/>
<path d="M20,164 H180" stroke="{GOLD}" stroke-width="1" opacity=".5"/>'''


def odile():
    # swan with raised dramatic feathered wing behind (Black Swan ballet energy)
    wing = "".join(
        f"M{bx},{by} Q{cx},{cy} {tx},{ty} Q{c2x},{c2y} {bx+14},{by-2} Z "
        for bx, by, cx, cy, tx, ty, c2x, c2y in [
            (96, 120, 84, 70, 104, 26, 104, 76),
            (112, 116, 106, 64, 128, 20, 124, 72),
            (128, 112, 130, 62, 152, 26, 144, 72),
            (144, 110, 152, 66, 174, 40, 160, 78),
            (158, 110, 172, 78, 192, 62, 174, 90),
        ])
    return f'''<path d="{wing}" fill="{GOLD}"/>
<path d="{SWAN}" fill="{GOLD}" stroke="{BLACK}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="70" cy="51" r="2" fill="{BLACK}"/>
<path d="M47,62 L59,51 L62,58 Z" fill="{CRIMSON}"/>'''


def arch():
    # couture-mirror arch, swan head & neck in negative, crimson beak
    neck = ("M64,74 L84,62 C92,52 112,50 118,64 C124,80 110,98 102,116 "
            "C94,136 100,158 124,176 L72,176 C70,150 74,128 84,108 "
            "C90,96 98,86 96,80 C92,74 84,76 76,79 Z")
    return f'''<path d="M44,180 V86 A56,56 0 0 1 156,86 V180 Z" fill="{GOLD}"/>
<path d="{neck}" fill="{BLACK}"/>
<path d="M64,74 L80,65 L78,77 Z" fill="{CRIMSON}"/>
<circle cx="102" cy="66" r="2.6" fill="{GOLD}"/>
<path d="M36,188 V86 A64,64 0 0 1 164,86 V188" fill="none" stroke="{GOLD}" stroke-width="1.2"/>'''


CONCEPTS = [
    ("eclipse", "Eclipse", "A black swan crossing a champagne moon. Bold, reads from across a room and on a 16px tab.", eclipse),
    ("line", "The Line", "One unbroken champagne stroke: water, body, an S-curve neck for Sanya. Quiet couture, like a tailor's chalk mark.", sline),
    ("odile", "Odile", "The ballet's black swan: raised knife-edge wing feathers and a crimson beak. The most theatrical option.", odile),
    ("arch", "The Mirror", "Swan neck cut from a couture-mirror arch, crimson beak as the only colour. Built for a monogram or a label.", arch),
]


def svg(inner, size=None, bg=None):
    s = f' width="{size}" height="{size}"' if size else ""
    b = f'<rect width="200" height="200" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"{s}>{b}{inner}</svg>'
