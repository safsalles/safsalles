"""Gera o cabeçalho do perfil em SVG. Os cartões vêm de assets/gerar_cartoes.py, no portfolio-ds."""
from pathlib import Path
from xml.sax.saxutils import escape

SAIDA = Path(__file__).resolve().parents[1] / "assets"
PRETO, BRANCO, CINZA, VERMELHO = "#111111", "#ffffff", "#c9c6c0", "#d62828"
SERIFA = "Georgia,'Times New Roman',serif"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


def texto(x, y, t, tam, cor, fonte=SANS):
    return f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" fill="{cor}">{escape(t)}</text>'


def svg(nome, larg, alt, titulo, corpo, margem=0):
    estilo = ("<style>@media (prefers-reduced-motion:no-preference){"
              ".faixa{animation:entra 1s ease-out both}"
              "@keyframes entra{from{transform:translateX(120px);opacity:0}to{transform:none;opacity:1}}}</style>")
    (SAIDA / nome).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {alt + margem}" width="{larg}" height="{alt + margem}" role="img">'
        f"<title>{escape(titulo)}</title>{estilo}"
        f'<clipPath id="c"><rect width="{larg}" height="{alt}" rx="12"/></clipPath>'
        f'<g clip-path="url(#c)"><rect width="{larg}" height="{alt}" fill="{PRETO}"/>{corpo}</g></svg>\n',
        encoding="utf-8")


def cabecalho():
    faixa = (f'<g class="faixa"><polygon points="640,0 760,0 600,240 480,240" fill="{BRANCO}"/>'
             f'<polygon points="790,0 816,0 656,240 630,240" fill="{VERMELHO}"/></g>')
    corpo = (faixa + texto(40, 96, "Sérgio Salles", 56, BRANCO, SERIFA)
             + texto(42, 136, "Cientista e analista de dados  |  Data scientist and analyst", 20, CINZA)
             + f'<rect x="42" y="156" width="56" height="4" fill="{VERMELHO}"/>'
             + texto(42, 196, "Python · SQL · Power BI · Tableau", 16, CINZA))
    svg("cabecalho.svg", 880, 240, "Sérgio Salles, cientista e analista de dados", corpo)


def cabecalho_celular():
    faixa = (f'<g class="faixa"><polygon points="452,0 496,0 316,270 272,270" fill="{BRANCO}"/>'
             f'<polygon points="508,0 519,0 339,270 328,270" fill="{VERMELHO}"/></g>')
    corpo = (faixa + texto(28, 78, "Sérgio Salles", 48, BRANCO, SERIFA)
             + f'<rect x="30" y="98" width="56" height="4" fill="{VERMELHO}"/>'
             + texto(28, 142, "Cientista e analista de dados", 21, CINZA)
             + texto(28, 172, "Data scientist and analyst", 21, CINZA)
             + texto(28, 212, "Python · SQL", 19, CINZA) + texto(28, 240, "Power BI · Tableau", 19, CINZA))
    svg("cabecalho-cel.svg", 480, 270, "Sérgio Salles, cientista e analista de dados", corpo)


def main():
    SAIDA.mkdir(exist_ok=True)
    cabecalho()
    cabecalho_celular()


if __name__ == "__main__":
    main()
