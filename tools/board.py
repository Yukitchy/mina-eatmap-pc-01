#!/usr/bin/env python3
"""見比べボード index.html と og.png を作る（shots/*.png → jpg）。"""
import pathlib, subprocess, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import V
ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://yukitchy.github.io/mina-eatmap-pc-01/"
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for p in (ROOT / "shots").glob("*.png"):
    Image.open(p).convert("RGB").save(p.with_suffix(".jpg"), quality=82)

FONT = '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@500;700;900&display=swap" rel="stylesheet">'
CSS = """*{box-sizing:border-box}body{margin:0;background:#F1EFEA;color:#121212;font:16px/1.7 Archivo,"Noto Sans JP",sans-serif}
.w{max-width:1280px;margin:0 auto;padding:0 40px}header{padding:28px 0 22px;border-bottom:4px solid #121212}header img{width:150px;height:auto;mix-blend-mode:multiply;display:block}
h1{font:900 44px/1.2 "Noto Sans JP";margin:18px 0 10px}header p{margin:0;max-width:760px}
.an{display:grid;grid-template-columns:300px 1fr;gap:40px;padding:40px 0;border-bottom:4px solid #121212}
.no{font:900 96px/.8 Archivo;font-stretch:62%;color:#1B8A3F}h2{font:900 24px/1.35 "Noto Sans JP";margin:14px 0 10px}.an p{margin:0 0 10px;font-size:15px}.fit{color:#5D5A54;font-size:14px!important}
.op{display:inline-block;margin-top:8px;background:#121212;color:#fff;text-decoration:none;font:800 14px/1 Archivo;letter-spacing:.06em;padding:14px 18px}
.sh{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{margin:0}figure a{display:block;border:3px solid #121212;background:#fff}figure img{display:block;width:100%;height:auto}
figcaption{font:800 12px/1 Archivo;letter-spacing:.12em;text-transform:uppercase;margin:0 0 8px;color:#5D5A54}
footer{padding:24px 0 60px;font-size:13px;color:#5D5A54}
@media(max-width:860px){.w{padding:0 16px}h1{font-size:30px}.an{grid-template-columns:1fr;gap:16px;padding:28px 0}.no{font-size:72px}.sh{grid-template-columns:1fr;gap:14px}}"""

rows = []
for i, (k, v) in enumerate(V.items(), 1):
    rows.append(f"""<section class="an"><div><div class="no">{i}</div><h2>{v['name']}</h2><p>{v['lead']}</p><p class="fit">向いている場面: {v['fit']}</p><a class="op" href="{k}/" target="_blank" rel="noopener">実寸で開く →</a></div>
<div class="sh"><figure><figcaption>1画面目 · 1280×800</figcaption><a href="{k}/" target="_blank" rel="noopener"><img src="shots/{k}-top.jpg" alt="案{i} {v['name']} の1画面目" width="1280" height="800" loading="lazy"></a></figure>
<figure><figcaption>スクロール後 · 1280×800</figcaption><a href="{k}/" target="_blank" rel="noopener"><img src="shots/{k}-mid.jpg" alt="案{i} {v['name']} のスクロール後" width="1280" height="800" loading="lazy"></a></figure></div></section>""")

html = f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>eatmap PCで開いた時の見た目 5案 | 見比べボード</title><link rel="icon" href="favicon.png">{FONT}
<meta property="og:type" content="website"><meta property="og:title" content="eatmap PCで開いた時の見た目 5案"><meta property="og:description" content="秋葉原ページの実データで、PC幅1280pxの骨格を5通り。スマホ版はそのまま。">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style></head><body><div class="w"><header><img src="logo-eat-1line.png" alt="EAT MAP"><h1>PCで開いた時の見た目 <span style="white-space:nowrap">5案</span></h1>
<p>秋葉原ページ（40軒・実写真）をそのまま使い、画面幅1024px以上の時だけ効く上書きで骨格を5通りに変えました。スマホ幅では今のページと同じ表示です。「実寸で開く」はPCで開いてください。</p></header>
{''.join(rows)}<footer>元データ: yukitchy.github.io/where-to-eat/akihabara/（本番は未変更）· 撮影: ヘッドレスChrome 1280×800</footer></div></body></html>"""
(ROOT / "index.html").write_text(html)

thumbs = "".join(f'<div><img src="../shots/{k}-top.jpg"><b>{i}</b></div>' for i, k in enumerate(V, 1))
og = f"""<!doctype html><meta charset="utf-8">{FONT}<style>body{{margin:0;width:1200px;height:630px;background:#F1EFEA;font-family:Archivo,"Noto Sans JP";overflow:hidden}}
.t{{padding:44px 56px 0;border-bottom:0}}.t img{{width:170px;mix-blend-mode:multiply}}h1{{font:900 76px/1.2 "Noto Sans JP";margin:18px 0 0}}h1 em{{font-style:normal;background:#121212;color:#fff;padding:0 .16em}}
.r{{position:absolute;left:56px;right:56px;bottom:56px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;border-top:6px solid #121212;padding-top:22px}}.r div{{position:relative}}.r img{{width:100%;display:block;border:3px solid #121212}}.r b{{position:absolute;left:0;top:0;background:#1B8A3F;color:#fff;font:900 30px/1 Archivo;font-stretch:62%;padding:4px 10px}}</style>
<div class="t"><img src="../logo-eat-1line.png"><h1>PCで開いた時の<br>見た目 <em>5案</em></h1></div><div class="r">{thumbs}</div>"""
(ROOT / "tools/_og.html").write_text(og)
subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630", "--virtual-time-budget=8000",
                f"--screenshot={ROOT/'og.png'}", f"file://{ROOT/'tools/_og.html'}"], stderr=subprocess.DEVNULL)
print("board ok")
