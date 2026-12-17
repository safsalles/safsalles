"""Gera as imagens SVG do perfil (direção A: preto, faixa diagonal no cabeçalho e a mesma faixa, bem leve, nos cartões)."""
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


def cartao(nome, numero, linha1, linha2, titulo):
    corpo = (f'<polygon points="236,0 270,0 150,180 116,180" fill="{BRANCO}" fill-opacity="0.06"/>'
             + texto(20, 42, titulo, 17, BRANCO, SERIFA)
             + texto(20, 100, numero, 34, BRANCO, SERIFA)
             + f'<rect x="20" y="114" width="32" height="3" fill="{VERMELHO}"/>'
             + texto(20, 142, linha1, 13, CINZA) + texto(20, 161, linha2, 13, CINZA))
    svg(nome, 286, 180, f"{titulo}: {numero} {linha1} {linha2}", corpo, margem=8)


def main():
    SAIDA.mkdir(exist_ok=True)
    cabecalho()
    cartao("6x1-pt.svg", "R$ 13,3 bi", "a mais por mês na folha", "com a jornada de 40h", "Fim da escala 6x1")
    cartao("6x1-en.svg", "R$ 13.3 bn", "more payroll per month", "with a 40-hour week", "End of the 6-day week")
    cartao("otb-pt.svg", "US$ 4,92 mi", "ainda por comprar", "nos próximos 3 meses", "Open to buy")
    cartao("otb-en.svg", "US$ 4.92 m", "still to be bought", "over the next 3 months", "Open to buy")
    cartao("futebol-pt.svg", "10", "jogadores que se completam,", "não os 10 mais fortes", "Escalação")
    cartao("futebol-en.svg", "10", "players who complement", "each other, not the top 10", "Football lineup")


if __name__ == "__main__":
    main()
