#!/usr/bin/env python3
"""第2弾の見比べボード r2/index.html と r2/og.png（shots/s*.png → jpg）。CSS・フォントは第1弾ボードと共通。"""
import pathlib, subprocess, sys, re
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build2 import V
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "tools/board.py").read_text()
FONT = re.search(r'FONT = \'(.*?)\'\n', src).group(1)
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1) + ".lk{font-size:14px!important;border-left:4px solid #1B8A3F;padding-left:10px}"
URL = "https://yukitchy.github.io/mina-eatmap-pc-01/r2/"
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "r2"; OUT.mkdir(exist_ok=True)
for k in V:
    for t in ("top", "mid"):
        Image.open(ROOT / f"shots/{k}-{t}.png").convert("RGB").save(ROOT / f"shots/{k}-{t}.jpg", quality=82)

rows = []
for i, (k, v) in enumerate(V.items(), 1):
    fig = lambda t, cap: f'<figure><figcaption>{cap} · 1280×800</figcaption><a href="../{k}/" target="_blank" rel="noopener"><img src="../shots/{k}-{t}.jpg" alt="案{i} {v["name"]} の{cap}" width="1280" height="800" loading="lazy"></a></figure>'
    rows.append(f"""<section class="an"><div><div class="no">{i}</div><h2>{v['name']}</h2><p>{v['lead']}</p><p class="lk">連動: {v['link']}</p><p class="fit">向いている場面: {v['fit']}</p><a class="op" href="../{k}/" target="_blank" rel="noopener">実寸で開く →</a></div>
<div class="sh">{fig('top', '1画面目')}{fig('mid', 'スクロール後')}</div></section>""")

html = f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>eatmap PC表示 左サイドバー＋地図 5案 | 見比べボード</title><link rel="icon" href="../favicon.png">{FONT}
<meta property="og:type" content="website"><meta property="og:title" content="eatmap PC表示 左サイドバー＋地図 5案"><meta property="og:description" content="案5「左サイドバー目次」に手描き地図を入れて、置き方と連動を5通り。秋葉原40軒の実データ。">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style></head><body><div class="w"><header><img src="../logo-eat-1line.png" alt="EAT MAP"><h1>左サイドバー＋地図 <span style="white-space:nowrap">5案</span></h1>
<p>第1弾の案5「左サイドバー目次」を土台に、サイドバーへ手描き地図（写真ピン）を入れました。5案の違いは、地図の大きさと置き場所、目次との分け方、ピンと店カードの連動のさせ方です。秋葉原の40軒と写真は本番のまま使っています。スマホ幅は今のページと同じ表示です。「実寸で開く」はPCで開いてください。</p></header>
{''.join(rows)}<footer><a href="../" style="color:inherit">第1弾の5案ボードはこちら</a> · 元データ: yukitchy.github.io/where-to-eat/akihabara/（本番は未変更）· 撮影: ヘッドレスChrome 1280×800</footer></div></body></html>"""
(OUT / "index.html").write_text(html)

thumbs = "".join(f'<div><img src="../shots/{k}-top.jpg"><b>{i}</b></div>' for i, k in enumerate(V, 1))
og = f"""<!doctype html><meta charset="utf-8">{FONT}<style>body{{margin:0;width:1200px;height:630px;background:#F1EFEA;font-family:Archivo,"Noto Sans JP";overflow:hidden}}
.t{{padding:44px 56px 0}}.t img{{width:170px;mix-blend-mode:multiply}}h1{{font:900 72px/1.2 "Noto Sans JP";margin:18px 0 0}}h1 em{{font-style:normal;background:#121212;color:#fff;padding:0 .16em}}
.r{{position:absolute;left:56px;right:56px;bottom:56px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;border-top:6px solid #121212;padding-top:22px}}.r div{{position:relative}}.r img{{width:100%;display:block;border:3px solid #121212}}.r b{{position:absolute;left:0;top:0;background:#1B8A3F;color:#fff;font:900 30px/1 Archivo;font-stretch:62%;padding:4px 10px}}</style>
<div class="t"><img src="../logo-eat-1line.png"><h1>左サイドバーに<br>地図を入れた <em>5案</em></h1></div><div class="r">{thumbs}</div>"""
(ROOT / "tools/_og2.html").write_text(og)
subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630", "--virtual-time-budget=8000",
                f"--screenshot={OUT/'og.png'}", f"file://{ROOT/'tools/_og2.html'}"], stderr=subprocess.DEVNULL)
print("board2 ok")
