"""Gera os cards SVG do README (estilo terminal ASCII, paleta neon).

Uso: python3 tools/gerar_svgs.py
Só biblioteca padrão. Edite o bloco CONFIG e rode de novo para atualizar os cards.
O gráfico de contribuições é gerado à parte pelo workflow (.github/scripts).
"""
import json
import random
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
ICONS = json.loads((Path(__file__).parent / 'icons.json').read_text(encoding='utf-8'))

# ------------------------------------------------------------------ CONFIG
USUARIO = 'EduardoFigueiredo05'
NOME = 'eduardo'                       # vai em pixel art no topo (letras minúsculas)
CARGO = 'desenvolvedor web'
STATUS = 'aberto a estágio · dev web'
LINKEDIN = 'linkedin.com/in/eduardo-soares-figueiredo'
EMAIL = ''                             # preencha para aparecer o botão e a linha de e-mail
CIDADE = 'são paulo, br'

# ------------------------------------------------------------------ PALETA "NEON SYNTH"
BG = '#0c0818'        # fundo índigo quase preto
PANEL = '#140d29'
BORDER = '#2c1e52'
DIV = '#1f1640'
TXT = '#f5f0ff'
MUTED = '#a99bd6'
DIM = '#6b5d9e'
PINK = '#ff2e97'
ORANGE = '#ff7a1a'
YELLOW = '#ffd60a'
CYAN = '#00e5ff'
VIOLET = '#9d5cff'
LIME = '#a6ff3d'
NEON = [PINK, CYAN, YELLOW, VIOLET, ORANGE, LIME]

MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
W = 880


def x(s):
    return escape(s, quote=True)


def defs_common(w, h):
    return (
        '<defs>'
        f'<linearGradient id="bd" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">'
        f'<stop stop-color="{PINK}" stop-opacity=".85"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".45"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".85"/></linearGradient>'
        f'<linearGradient id="hot" x1="0" x2="1"><stop stop-color="{PINK}"/><stop offset=".55" stop-color="{ORANGE}"/>'
        f'<stop offset="1" stop-color="{YELLOW}"/></linearGradient>'
        f'<linearGradient id="cool" x1="0" x2="1"><stop stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>'
        f'<radialGradient id="glowp" cx="1" cy="0" r="1"><stop stop-color="{PINK}" stop-opacity=".16"/>'
        f'<stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="glowc" cx="0" cy="1" r="1"><stop stop-color="{CYAN}" stop-opacity=".10"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>'
        '<pattern id="sl" width="3" height="3" patternUnits="userSpaceOnUse">'
        '<rect width="3" height="1" fill="#fff" fill-opacity=".025"/></pattern>'
        f'<clipPath id="fc"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10"/></clipPath>'
        '</defs>'
    )


def card(name, h, title, label_num, label_path, right, body, css='', w=W):
    """Moldura padrão: fundo, brilhos, borda em degradê, barra de título."""
    head = ''
    if label_num:
        head += f'<text x="24" y="29" font-size="14"><tspan fill="{PINK}">[{label_num}]</tspan><tspan fill="{MUTED}"> {x(label_path)}</tspan></text>'
    else:
        head += f'<text x="24" y="29" font-size="14" fill="{MUTED}">{x(label_path)}</text>'
    dots = (f'<circle cx="{w-70}" cy="0" r="0"/>')  # placeholder neutro
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="t" xml:space="preserve">\n<title id="t">{x(title)}</title>\n'
        f'<style>text{{font-family:{MONO};white-space:pre}}'
        '.bk{animation:bk 1.1s steps(1,end) infinite}@keyframes bk{0%{opacity:1}50%,100%{opacity:0}}'
        f'{css}</style>\n'
        + defs_common(w, h)
        + f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}"/>'
        + f'<g clip-path="url(#fc)"><rect width="{w}" height="{h}" fill="url(#glowp)"/>'
        + f'<rect width="{w}" height="{h}" fill="url(#glowc)"/></g>'
        + head + right
        + f'<path d="M1 46H{w-1}" stroke="{DIV}"/>'
        + body
        + f'<rect width="{w}" height="{h}" rx="10" fill="url(#sl)"/>'
        + f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="none" stroke="url(#bd)"/>'
        + '\n</svg>\n'
    )
    del dots
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding='utf-8')
    print(f'{name}: {len(svg)//1024} KB')


def right_label(text, w=W, dot=None, arrow=False):
    s = ''
    if arrow:
        s += (f'<text x="{w-44}" y="29" font-size="14" fill="{MUTED}" text-anchor="end">{x(text)}</text>'
              f'<path d="M{w-36} 28L{w-28} 20M{w-34} 20H{w-28}V26" fill="none" stroke="{CYAN}" stroke-width="1.5"/>')
    else:
        s += f'<text x="{w-24}" y="29" font-size="14" fill="{MUTED}" text-anchor="end">{x(text)}</text>'
    if dot:
        cx = w - 24 - len(text) * 8.4 - 14
        s += f'<circle class="bk" cx="{cx:.0f}" cy="24" r="4" fill="{dot}"/>'
        s += f'<circle cx="{cx:.0f}" cy="24" r="8" fill="{dot}" fill-opacity=".15"/>'
    return s


def rain(w, h, cols, seed, top=50, opacity=.28, colors=(PINK, CYAN, VIOLET)):
    """Chuva de caracteres ao fundo (estilo matrix), colorida."""
    rnd = random.Random(seed)
    chars = 'ABCDEFHKMNTXZ0123456789<>/{}=+*#:'
    out = [f'<g clip-path="url(#fc)" opacity="{opacity}">']
    xs = sorted(rnd.sample(range(14, w - 10, 15), cols))
    for cx in xs:
        n = rnd.randint(6, 14)
        color = rnd.choice(colors)
        dur = rnd.uniform(5, 11)
        start = -n * 14 - rnd.randint(0, 60)
        spans = ''.join(
            f'<tspan x="{cx}" dy="14" fill-opacity="{(i+1)/n:.2f}"'
            + (f' fill="{TXT}"' if i == n - 1 else '') + f'>{x(rnd.choice(chars))}</tspan>'
            for i in range(n))
        out.append(f'<text class="rn" font-size="11" fill="{color}" y="{start}" '
                   f'style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s">{spans}</text>')
    out.append('</g>')
    css = '.rn{animation:rn linear infinite}@keyframes rn{from{transform:translateY(0)}to{transform:translateY(%dpx)}}' % (h + 220)
    return ''.join(out), css


def ascii_block(lines, x0, y0, size, color, lh=None, cls=''):
    """Desenha arte ASCII com largura fixa por caractere (não depende da fonte)."""
    cw = size * 0.6
    lh = lh or size * 1.2
    out = []
    for i, line in enumerate(lines):
        stripped = line.lstrip(' ')
        lead = len(line) - len(stripped)
        stripped = stripped.rstrip(' ')
        if not stripped:
            continue
        c = color(i) if callable(color) else color
        out.append(f'<text x="{x0 + lead*cw:.1f}" y="{y0 + i*lh:.1f}" font-size="{size}" fill="{c}" '
                   f'textLength="{len(stripped)*cw:.1f}" {cls}>{x(stripped)}</text>')
    return ''.join(out)


def frames(frame_svgs, duration, name):
    """Anima uma sequência de quadros trocando a opacidade (como um flipbook)."""
    n = len(frame_svgs)
    pct = 100 / n
    css = (f'.{name}{{opacity:0;animation:{name}k {duration}s steps(1,end) infinite}}'
           f'@keyframes {name}k{{0%{{opacity:1}}{pct:.4f}%,100%{{opacity:0}}}}')
    body = ''.join(f'<g class="{name}" style="animation-delay:{i*duration/n:.3f}s">{f}</g>'
                   for i, f in enumerate(frame_svgs))
    return body, css


def icon(key, x0, y0, size, fill):
    return (f'<svg x="{x0}" y="{y0}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="{fill}">'
            f'<title>{x(ICONS[key]["title"])}</title><path d="{ICONS[key]["path"]}"/></svg>')


# ================================================================== HERO
FONT = {
    'a': ['.....', '.....', '.###.', '....#', '.####', '#...#', '.####'],
    'b': ['#....', '#....', '####.', '#...#', '#...#', '#...#', '####.'],
    'd': ['....#', '....#', '.####', '#...#', '#...#', '#...#', '.####'],
    'e': ['.....', '.....', '.###.', '#...#', '#####', '#....', '.###.'],
    'i': ['..#..', '.....', '.##..', '..#..', '..#..', '..#..', '.###.'],
    'o': ['.....', '.....', '.###.', '#...#', '#...#', '#...#', '.###.'],
    'r': ['.....', '.....', '#.##.', '##..#', '#....', '#....', '#....'],
    'u': ['.....', '.....', '#...#', '#...#', '#...#', '#..##', '.##.#'],
}


def hero():
    H = 650
    rn, rn_css = rain(W, H, 34, seed=5, opacity=.22)
    cell, gap = 13, 1
    step = cell + gap
    x0, y0 = 52, 80
    width = len(NOME) * 6 * step - step
    px = [f'<linearGradient id="nm" x1="{x0}" x2="{x0+width}" gradientUnits="userSpaceOnUse">'
          f'<stop stop-color="{PINK}"/><stop offset=".55" stop-color="{ORANGE}"/><stop offset="1" stop-color="{YELLOW}"/></linearGradient>']
    shadow, front = [], []
    for ci, ch in enumerate(NOME):
        for r, row in enumerate(FONT[ch]):
            for c, on in enumerate(row):
                if on != '#':
                    continue
                X = x0 + (ci * 6 + c) * step
                Y = y0 + r * step
                shadow.append(f'<rect x="{X+4}" y="{Y+4}" width="{cell}" height="{cell}"/>')
                d = (ci * 6 + c) * 0.025
                front.append(f'<rect class="pp" style="animation-delay:{d:.3f}s" x="{X}" y="{Y}" width="{cell}" height="{cell}"/>')
    name_svg = (f'<defs>{px[0]}<filter id="gw" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="6"/></filter></defs>'
                f'<g fill="#3b1260">{"".join(shadow)}</g>'
                f'<g fill="url(#nm)" filter="url(#gw)" opacity=".55">{"".join(front)}</g>'
                f'<g fill="url(#nm)">{"".join(front)}</g>'
                f'<rect class="gl" x="{x0-120}" y="{y0-6}" width="70" height="{7*step+12}" fill="#fff" fill-opacity=".18"/>')
    # brilho que varre o nome só por cima dos pixels
    name_svg = name_svg.replace(f'<rect class="gl"', f'<clipPath id="nc">{"".join(front)}</clipPath><rect clip-path="url(#nc)" class="gl"')

    # monitor ASCII à direita
    mon = [
        ".-------------------------.",
        "| .---------------------. |",
        "| |                     | |",
        "| |                     | |",
        "| |                     | |",
        "| |                     | |",
        "| '---------------------' |",
        "'-----------.  .----------'",
        "        .---'  '---.",
        "        '----------'",
    ]
    mx, my, ms = 662, 76, 11
    cw = ms * .6
    mon_svg = ascii_block(mon, mx, my, ms, lambda i: CYAN if i < 7 else VIOLET, lh=14)
    code = [('</>', PINK), ('$ npm run dev', YELLOW), ('ready on :3000', LIME)]
    for i, (t, c) in enumerate(code):
        mon_svg += f'<text class="ln" style="animation-delay:{0.6+i*0.7:.1f}s" x="{mx+4*cw:.1f}" y="{my+(2+i)*14:.1f}" font-size="{ms}" fill="{c}">{x(t)}</text>'
    mon_svg += f'<rect class="bk" x="{mx+4*cw:.1f}" y="{my+5*14-10:.1f}" width="{cw:.1f}" height="12" fill="{CYAN}"/>'

    role = (f'<text x="56" y="252" font-size="24"><tspan fill="{PINK}">&gt;</tspan>'
            f'<tspan fill="{TXT}"> {x(CARGO)}</tspan></text>'
            f'<rect class="bk" x="{56 + (len(CARGO)+2)*14.4 + 4:.0f}" y="233" width="13" height="24" fill="{CYAN}"/>')

    intro = [
        'construo interfaces em react e typescript e apis em laravel e php.',
        'gosto de produto bem acabado: responsivo, acessível e testado.',
    ]
    intro_svg = ''.join(f'<text x="56" y="{330 + i*28}" font-size="17" fill="{TXT}">{x(t)}</text>' for i, t in enumerate(intro))
    links = f'in/eduardo-soares-figueiredo · @{USUARIO} · {CIDADE}'
    intro_svg += f'<text x="56" y="420" font-size="14" fill="{MUTED}">{x(links)}</text>'

    # barra pontilhada + "carregamento" neon
    bar = f'<path d="M56 448H{W-56}" stroke="{BORDER}" stroke-dasharray="2 4"/>'
    for i in range(24):
        c = NEON[i % 3]
        bar += f'<rect class="dq" style="animation-delay:{i*0.08:.2f}s" x="{W-56-24*10+i*10}" y="444" width="7" height="8" fill="{c}"/>'

    sobre = [
        'Estudo Sistemas para Internet no Centro Universitário Senac.',
        'Trabalho com suporte e desenvolvimento na Pulnet Tecnologia.',
        'Busco estágio em desenvolvimento · remoto ou híbrido em SP.',
    ]
    cat = f'<text class="ln" x="56" y="494" font-size="16"><tspan fill="{CYAN}">$</tspan><tspan fill="{MUTED}"> cat sobre.txt</tspan></text>'
    for i, t in enumerate(sobre):
        cat += f'<text class="ln" style="animation-delay:{0.4+i*0.35:.2f}s" x="56" y="{528+i*28}" font-size="16" fill="{TXT}">{x(t)}</text>'
    cat += (f'<text class="ln" style="animation-delay:1.6s" x="56" y="{528+3*28}" font-size="16" fill="{CYAN}">$</text>'
            f'<rect class="bk" x="74" y="{528+3*28-14}" width="10" height="17" fill="{PINK}"/>')

    css = (rn_css
           + '.pp{animation:pp .5s ease both}@keyframes pp{from{opacity:0}to{opacity:1}}'
           + '.gl{animation:gl 5s ease-in-out 1s infinite}@keyframes gl{0%{transform:translateX(0) skewX(-15deg)}55%,100%{transform:translateX(780px) skewX(-15deg)}}'
           + '.ln{opacity:0;animation:ln .5s ease forwards}@keyframes ln{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}'
           + '.dq{animation:dq 1.9s ease-in-out infinite;opacity:.15}@keyframes dq{0%,100%{opacity:.15}50%{opacity:1}}')
    title = (f'{NOME} · {CARGO} · ' + ' '.join(intro) + ' ' + ' '.join(sobre))
    card('hero.svg', H, title, None, f'~/{NOME}', right_label(STATUS, dot=LIME),
         rn + name_svg + mon_svg + role + intro_svg + bar + cat, css)


# ================================================================== BOTÕES
BTN_ICONS = {
    'linkedin': '<path d="M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z"/>',
    'email': '<path d="M0 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v.217l7 4.2 7-4.2V4a1 1 0 0 0-1-1zm13 2.383-4.708 2.825L15 11.105zm-.034 6.876-5.64-3.471L8 9.583l-1.326-.795-5.64 3.47A1 1 0 0 0 2 13h12a1 1 0 0 0 .966-.741M1 11.105l4.708-2.897L1 5.383z"/>',
}


def button(slug, label, color, icon_svg):
    w, h = 172, 46
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t" xml:space="preserve">\n'
           f'<title id="t">{x(label)}</title>\n<style>text{{font-family:{MONO}}}</style>\n'
           f'<defs><linearGradient id="b" x1="0" x2="1"><stop stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity=".15"/></linearGradient></defs>'
           f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="url(#b)"/>'
           f'<path d="M14 .5H70" stroke="{color}" stroke-width="2"/>'
           f'{icon_svg}'
           f'<text x="46" y="28.5" font-size="15" fill="{TXT}">{x(label)}</text>'
           f'<path d="M{w-26} 26L{w-19} 19M{w-24} 19H{w-19}V24" fill="none" stroke="{color}" stroke-width="1.6"/>\n</svg>\n')
    (OUT / f'btn-{slug}.svg').write_text(svg, encoding='utf-8')


def buttons():
    button('linkedin', 'linkedin', CYAN,
           f'<svg x="16" y="14" width="18" height="18" viewBox="0 0 16 16" fill="{CYAN}">{BTN_ICONS["linkedin"]}</svg>')
    button('github', 'github', PINK, icon('github', 16, 14, 18, PINK))
    if EMAIL:
        button('email', 'e-mail', YELLOW,
               f'<svg x="16" y="14" width="18" height="18" viewBox="0 0 16 16" fill="{YELLOW}">{BTN_ICONS["email"]}</svg>')
    print('botões ok')


# ================================================================== PROJETOS
def project(fname, num, slug, name, lines, tags, badge, art, css, right, title_extra=''):
    H = 224
    tx = 300
    body = art
    body += (f'<text x="{tx}" y="104" font-size="30" fill="url(#hot)" '
             f'textLength="{len(name)*18:.0f}" lengthAdjust="spacingAndGlyphs">{x(name)}</text>')
    for i, l in enumerate(lines):
        body += f'<text x="{tx}" y="{136+i*22}" font-size="15" fill="{TXT}">{x(l)}</text>'
    tag_svg = f'<text x="{tx}" y="{136+len(lines)*22+14}" font-size="13">'
    for i, t in enumerate(tags):
        if i:
            tag_svg += f'<tspan fill="{DIM}"> · </tspan>'
        tag_svg += f'<tspan fill="{NEON[(i+num) % len(NEON)]}">{x(t)}</tspan>'
    body += tag_svg + '</text>'
    if badge:
        bw = len(badge) * 7.8 + 24
        body += (f'<rect x="{W-24-bw:.0f}" y="66.5" width="{bw:.0f}" height="24" rx="12" fill="{PINK}" fill-opacity=".1" stroke="{PINK}" stroke-opacity=".5"/>'
                 f'<text x="{W-24-bw/2:.0f}" y="83" font-size="13" fill="{PINK}" text-anchor="middle">{x(badge)}</text>')
    title = f'{name} · ' + ' '.join(lines) + ' · ' + ' · '.join(tags) + title_extra
    card(fname, H, title, f'{num:02d}', f'~/{slug}', right, body, css)


def proj_pulnet():
    rack = [
        ".--------------------.",
        "| [::] ======   o  o |",
        "|--------------------|",
        "| [::] ======   o  o |",
        "|--------------------|",
        "| [::] ======   o  o |",
        "'--------------------'",
        "   |_|          |_|",
    ]
    x0, y0, s = 44, 86, 13
    cw, lh = s * .6, 17
    art = ascii_block(rack, x0, y0, s, lambda i: CYAN if '[' in rack[i] else VIOLET, lh=lh)
    rnd = random.Random(3)
    leds = ''
    for row in (1, 3, 5):
        for col in (15, 18):
            c = rnd.choice([LIME, PINK, YELLOW])
            leds += (f'<circle class="led" style="animation-delay:{rnd.uniform(0,1.6):.2f}s;animation-duration:{rnd.uniform(.6,1.6):.2f}s" '
                     f'cx="{x0+col*cw+cw/2:.1f}" cy="{y0+row*lh-4.5:.1f}" r="3.6" fill="{c}"/>')
    # cobre os "o" do texto com os leds
    art = art.replace('o  o', '    ')
    art += leds
    css = '.led{animation:led 1s steps(1,end) infinite}@keyframes led{0%{opacity:1}50%{opacity:.2}100%{opacity:1}}'
    project('proj-pulnet.svg', 1, 'pulnet', 'sitePulnet',
            ['site institucional da Pulnet Tecnologia, consultoria de TI',
             'onde trabalho. feito com next.js (app router) e tailwind.'],
            ['next.js', 'react', 'typescript', 'tailwind css'], 'cliente real', art, css,
            right_label('abrir', arrow=True))


def proj_coffee():
    cup = [
        "",
        "",
        "  .-------------.",
        "  |             |---.",
        "  |    café     |   |",
        "  |             |---'",
        "   \\___________/",
        " '-----------------'",
    ]
    x0, y0, s = 44, 72, 14
    cw, lh = s * .6, 17
    art = ascii_block(cup, x0, y0, s, lambda i: YELLOW if 'café' in cup[i] else ORANGE, lh=lh)
    steams = [
        ["      (   )  (", "       ) (  )  )"],
        ["       ) (   )", "      (   )  ("],
        ["      ( )  (  )", "       (  )  )"],
        ["       )  ( )", "      (  )  (  )"],
    ]
    fr = [ascii_block(st, x0, y0, s, PINK, lh=lh) for st in steams]
    fb, fcss = frames(fr, 1.6, 'st')
    art += fb
    project('proj-coffee.svg', 2, 'coffee-delivery', 'Coffee Delivery',
            ['e-commerce de cafeteria: catálogo, carrinho persistido e',
             'checkout validado com zod, com cep automático pela viacep.'],
            ['react', 'typescript', 'tailwind', 'vite', 'vitest'], 'projeto final · senac', art, fcss,
            right_label('abrir', arrow=True))


def proj_futbot():
    board = [
        ".-----------.-----------.",
        "|           |           |",
        "|--.        |        .--|",
        "|  |       (|)       |  |",
        "|--'        |        '--|",
        "|           |           |",
        "'-----------'-----------'",
    ]
    x0, y0, s = 40, 82, 13
    cw, lh = s * .6, 17
    art = ascii_block(board, x0, y0, s, '#4fb83a', lh=lh)
    # jogadores (x = 4-3-3 simplificado) e bola em movimento
    home = [(3, 1), (3, 5), (6, 2), (6, 4), (9, 3)]
    away = [(21, 1), (21, 5), (18, 2), (18, 4), (15, 3)]
    for cx, cy in home:
        art += f'<circle cx="{x0+cx*cw:.1f}" cy="{y0+cy*lh-4:.1f}" r="4.2" fill="{PINK}"/>'
    for cx, cy in away:
        art += f'<circle cx="{x0+cx*cw:.1f}" cy="{y0+cy*lh-4:.1f}" r="4.2" fill="{CYAN}"/>'
    bx, by = x0 + 3 * cw, y0 + 1 * lh - 4
    pts = [(3, 1), (6, 2), (9, 3), (6, 4), (3, 5), (9, 3), (15, 3), (12.5, 3)]
    kf = ''.join(f'{i*100/(len(pts)-1):.1f}%{{transform:translate({(p[0]-3)*cw:.1f}px,{(p[1]-1)*lh:.1f}px)}}' for i, p in enumerate(pts))
    art += f'<circle class="bl" cx="{bx:.1f}" cy="{by:.1f}" r="3.2" fill="{YELLOW}"/>'
    css = f'.bl{{animation:bl 6s ease-in-out infinite}}@keyframes bl{{{kf}}}'
    project('proj-futbot.svg', 3, 'futbot', 'FutBot',
            ['comentarista de futebol com google gemini: a ia responde',
             'em json, a api valida e o front anima a prancheta tática.'],
            ['python', 'fastapi', 'react', 'tailwind', 'gemini'], 'ia generativa', art, css,
            right_label('abrir', arrow=True))


def proj_coinest():
    x0, y0, s = 44, 72, 13
    cw = s * .6
    axis = [
        "R$",
        "|",
        "|",
        "|",
        "|",
        "|",
        "+----------------------",
        "  jan fev mar abr mai jun",
    ]
    lh = 16
    art = ascii_block(axis, x0, y0, s, lambda i: MUTED if i == 7 else DIM, lh=lh)
    base = y0 + 6 * lh - 10
    heights = [38, 58, 30, 70, 52, 80]
    colors = [PINK, ORANGE, YELLOW, LIME, CYAN, VIOLET]
    for i, (h, c) in enumerate(zip(heights, colors)):
        bx = x0 + (3 + i * 4) * cw
        art += (f'<rect class="eq" style="animation-delay:-{i*0.37:.2f}s;animation-duration:{1.6+i*0.21:.2f}s" '
                f'x="{bx:.1f}" y="{base-h:.1f}" width="{cw*2.2:.1f}" height="{h}" rx="2" fill="{c}"/>')
    css = ('.eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq ease-in-out infinite alternate}'
           '@keyframes eq{from{transform:scaleY(.35)}to{transform:scaleY(1)}}')
    project('proj-coinest.svg', 4, 'coinest', 'COINEST',
            ['dashboard de finanças pessoais em javascript puro,',
             'com dados salvos no localstorage e zero servidor.'],
            ['html', 'css', 'javascript', 'localstorage'], 'vanilla js', art, css,
            right_label('abrir', arrow=True))


# ================================================================== STACK
STACK = ['html5', 'css', 'javascript', 'typescript', 'react', 'nextdotjs', 'vuedotjs', 'angular', 'tailwindcss', 'bootstrap',
         'jquery', 'vite', 'php', 'laravel', 'openjdk', 'python', 'fastapi', 'googlegemini', 'git', 'github']


def stack():
    H = 232
    per_row = 10
    size = 34
    gapx = (W - 2 * 60) / per_row
    body = ''
    for i, key in enumerate(STACK):
        r, c = divmod(i, per_row)
        cx = 60 + c * gapx + gapx / 2 - size / 2
        cy = 76 + r * 74
        color = NEON[(c + r * 2) % len(NEON)]
        body += (f'<g class="ic" style="animation-delay:{i*0.14:.2f}s">'
                 f'<circle cx="{cx+size/2:.1f}" cy="{cy+size/2:.1f}" r="27" fill="{color}" fill-opacity=".07"/>'
                 + icon(key, round(cx, 1), cy, size, color) + '</g>')
    body += (f'<defs><linearGradient id="gs"><stop stop-color="#fff" stop-opacity="0"/>'
             f'<stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
             f'<g clip-path="url(#fc)"><rect class="sw" x="-160" y="47" width="140" height="{H-48}" fill="url(#gs)"/></g>')
    css = ('.ic{animation:ic 3.4s ease-in-out infinite}@keyframes ic{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}'
           '.sw{animation:sw 6s ease-in-out infinite}@keyframes sw{0%{transform:translateX(0) skewX(-12deg)}60%,100%{transform:translateX(1180px) skewX(-12deg)}}')
    names = ', '.join(ICONS[k]['title'] for k in STACK)
    card('stack.svg', H, f'Stack: {names}', '05', '$ ls ~/stack', right_label(f'{len(STACK)} itens'), body, css)


# ================================================================== CONTATO
def contato():
    H = 318
    rn, rn_css = rain(W, H, 26, seed=11, opacity=.18)
    env = [
        ".-------------------------.",
        "|\\                       /|",
        "| \\                     / |",
        "|  \\                   /  |",
        "|   \\_______   _______/   |",
        "|           \\_/           |",
        "|                         |",
        "'-------------------------'",
    ]
    x0, y0, s = 60, 100, 13
    cw, lh = s * .6, 18
    art = ascii_block(env, x0, y0, s, lambda i: CYAN if i in (0, 7) else VIOLET, lh=lh)
    hx, hy = x0 + 13 * cw, y0 + 3 * lh - 4
    art += (f'<g class="hb" style="transform-origin:{hx:.1f}px {hy:.1f}px">'
            f'<path d="M{hx:.1f} {hy+8:.1f}l-9-9a5.3 5.3 0 0 1 9-5.3a5.3 5.3 0 0 1 9 5.3z" fill="{PINK}"/></g>')
    tx = 340
    body = rn + art
    body += f'<text x="{tx}" y="126" font-size="36" fill="url(#hot)">bora conversar?</text>'
    body += f'<text x="{tx}" y="160" font-size="16" fill="{TXT}">estágio, freela ou só trocar ideia sobre código.</text>'
    contacts = [LINKEDIN, f'github.com/{USUARIO}'] + ([EMAIL] if EMAIL else [])
    for i, c in enumerate(contacts):
        body += (f'<text x="{tx}" y="{208+i*30}" font-size="17"><tspan fill="{PINK}">&gt;</tspan>'
                 f'<tspan fill="{TXT}"> {x(c)}</tspan></text>')
    css = rn_css + '.hb{animation:hb 1.3s ease-in-out infinite}@keyframes hb{0%,100%{transform:scale(1)}15%{transform:scale(1.25)}30%{transform:scale(1)}45%{transform:scale(1.15)}}'
    card('contato.svg', H, 'bora conversar? estágio, freela ou só trocar ideia — ' + ' · '.join(contacts),
         '07', '~/contato', right_label('-- EOF --'), body, css)


def placeholder_contrib():
    """Card provisório; o workflow troca pelo gráfico real na primeira execução."""
    p = OUT / 'contribuicoes.svg'
    if p.exists():
        return
    body = (f'<text x="440" y="150" font-size="16" fill="{MUTED}" text-anchor="middle">gerando gráfico de contribuições…</text>'
            f'<text x="440" y="178" font-size="13" fill="{DIM}" text-anchor="middle">aparece após a primeira execução do workflow</text>')
    card('contribuicoes.svg', 320, 'Contribuições do último ano, desenhadas em ASCII', '06', '~/contribuições',
         right_label('github actions'), body)


if __name__ == '__main__':
    hero()
    buttons()
    proj_pulnet()
    proj_coffee()
    proj_futbot()
    proj_coinest()
    stack()
    contato()
    placeholder_contrib()
