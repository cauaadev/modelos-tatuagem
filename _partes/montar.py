"""Gera as páginas finais colocando os desenhos (desenhos.svg) no lugar de {{DESENHOS}}.

Também coloca em cada modelo uma etiqueta "Modelo de demonstração" com link de volta
para a página dos 3 modelos. No site de um cliente de verdade, apague o bloco que começa
em <!-- etiqueta de demonstração --> no index.html gerado.
"""
from pathlib import Path

ETIQUETA = """
	<!-- etiqueta de demonstração -->
	<a id="demo-tag" href="../" style="position:fixed;left:12px;bottom:12px;z-index:50;background:#151413;color:#f2efe9;font:600 13px/1.2 system-ui,sans-serif;padding:9px 12px;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.3)">Esboço de demonstração · ver os 3</a>
	<script>if (self !== top) document.getElementById('demo-tag').remove();</script>
</body>"""

base = Path(__file__).resolve().parent
sprite = (base / "desenhos.svg").read_text()
for src, dst in [("modelo-1.html", "modelo-1-flash"), ("modelo-2.html", "modelo-2-portfolio"), ("modelo-3.html", "modelo-3-zine")]:
    html = (base / src).read_text()
    assert html.count("{{DESENHOS}}") == 1 and html.count("</body>") == 1, src
    html = html.replace("{{DESENHOS}}", sprite).replace("</body>", ETIQUETA)
    out = base.parent / dst
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(html)
    print(dst, "ok")
