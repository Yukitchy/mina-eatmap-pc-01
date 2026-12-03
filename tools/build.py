#!/usr/bin/env python3
"""eatmap 秋葉原ページ(本番の写し)に、PC幅(1024px以上)だけ効く上書きを足して5案を作る。
スマホ幅では何も変わらない(CSSはmin-width:1024px、JSもその幅の時だけ並べ替える)。"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path.home() / "where-to-eat/akihabara/index.html"
LIVE = "https://yukitchy.github.io/where-to-eat/"

COMMON_JS = r"""(function(){if(!matchMedia('(min-width:1024px)').matches)return;
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function el(t,c){var e=document.createElement(t);e.className=c;return e}
var head=$('.top').parentElement,heroC=$('.hero').parentElement,mood=$('.col.mood'),main=mood.nextElementSibling;
var map=$('#map').parentNode,maphd=$('.maphd',main),gp=maphd.nextElementSibling,nowl=$('#nowlist'),leg=$(':scope>.lg',main);
var secs=$$(':scope>section',main),cards=$$(':scope>article',main),know=$('.know'),crd=$('.crd');
document.body.classList.add('pc');
%s
})();"""

V = {}
V["a"] = dict(name="中央カラム・雑誌組み", lead="縦の流れはスマホと同じ。広くなった横幅は「写真と文を横に並べる」ことだけに使う。改修がいちばん小さい。",
 fit="スマホ版と同じ順番で読ませたい／実装を軽く済ませたい", css="""
.col{max-width:1120px;padding-left:40px;padding-right:40px}.col[style*="padding:0"]{max-width:1040px}
h1{font-size:96px;margin:18px 0 22px}.hero.mos{height:520px}.mood{padding-top:30px}.mood .chips{gap:10px}.mood button{min-height:96px;font-size:12px}.mood button img{height:36px}
.mapwrap{display:grid;grid-template-columns:1fr 560px;gap:40px;align-items:end;margin-top:40px;padding-bottom:40px;border-bottom:4px solid var(--ink)}
.mt2 .maphd{flex-direction:column;align-items:flex-start;margin:0 0 12px}.mt2 h2.map{font-size:64px;line-height:.9}.mt2 .lg{flex-direction:column;gap:10px;margin-top:18px}
.wall.w2{grid-template-columns:repeat(4,1fr)}.wall.w2 .tile:last-child:nth-child(odd){grid-column:auto;aspect-ratio:1/1}
.card{display:grid;grid-template-columns:560px 1fr;grid-template-rows:repeat(8,auto) 1fr;column-gap:40px;padding:40px 0}.card>*{grid-column:2}.card>.car,.card>.ph,.card>.photo-wrap{grid-column:1;grid-row:1/-1;align-self:start}.card .big{font-size:88px}.card .hd h3{font-size:28px}
""", js="""var mw=el('div','mapwrap'),mt=el('div','mt2');mt.append(maphd,gp,nowl,leg);mw.append(mt,map);main.insertBefore(mw,main.firstChild);""")

V["b"] = dict(name="地図固定の左右分割", lead="左に地図を貼りっぱなしにして、右だけスクロール。ピンを押すと右の店へ飛ぶ。地図を見ながら選ぶ人向け。",
 fit="土地勘のない旅行者が「駅からどっち？」で選ぶ", css="""
.col{max-width:none;padding-left:40px;padding-right:40px}h1{font-size:80px;margin:14px 0 22px}
.split{display:grid;grid-template-columns:minmax(0,1fr) 680px;border-top:4px solid var(--ink)}
.sl{position:sticky;top:0;height:100vh;padding:20px 40px 24px;display:flex;flex-direction:column;border-right:4px solid var(--ink)}
.sl .maphd{margin:0 0 6px}.sl>div:has(#map){flex:1;min-height:0}.sl #map{width:100%;height:100%;background:#E9E8E4}.sl .lg{margin-top:12px}
.sr>.col{padding:0 40px!important;max-width:none}.sr>.col:first-child{padding-top:28px!important}.sr>.col.mood{padding-top:24px!important}.sr .hero.mos{height:380px}
.sr .wall.w2{grid-template-columns:repeat(3,1fr)}.sr .wall.w2 .tile:last-child:nth-child(odd){grid-column:auto;aspect-ratio:1/1}
.sr .know{margin-top:40px}.sr .crd{max-width:none;padding-left:40px;padding-right:40px}
""", js="""var sp=el('div','split'),L=el('aside','sl'),R=el('div','sr');L.append(maphd,gp,nowl,map,leg);head.after(sp);sp.append(L,R);R.append(heroC,mood,main,know,crd);""")

V["c"] = dict(name="地図入り3列グリッド", lead="写真の壁と店カードを1つにまとめ、3列の一覧に。地図も1枚のカードとして左上に入る。スクロール量はスマホの約3分の1。",
 fit="40軒をざっと見比べて決めたい", css="""
.col{max-width:1200px;padding-left:40px;padding-right:40px}.col[style*="padding:0"]{max-width:1120px}
h1{font-size:88px;margin:18px 0 22px}.hero.mos{grid-template-columns:2fr 1fr 1fr;grid-template-rows:1fr;height:400px}.hero.mos>:first-child{grid-row:auto}
.mood{padding-top:30px}.col>section{display:none}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 32px;grid-auto-flow:dense;margin-top:40px}
.maptile{grid-column:span 2;grid-row:span 2;border-top:4px solid var(--ink);padding-top:16px}.maptile .maphd{margin:0 0 6px}
.grid .card{padding:16px 0 0;border-bottom:0;border-top:4px solid var(--ink)}.grid .big{font-size:56px}.grid .hd h3{font-size:20px}.grid .jp{font-size:22px}.grid .tx{font-size:15px}.grid .strip{white-space:normal}
""", js="""var g=el('div','grid'),mt=el('div','maptile');mt.append(maphd,gp,nowl,map,leg);g.append(mt);cards.forEach(function(c){g.append(c)});main.append(g);""")

V["d"] = dict(name="全幅ヒーロー＋ポスター見出し", lead="写真3枚を画面いっぱいに広げ、見出しをポスターの大きさで1行に。地図は中央、店は2列。最初の1画面で街の空気を見せる。",
 fit="SNSやQRから初めて来た人に、まず「行きたい」と思わせる", css="""
body{overflow-x:hidden}.col{max-width:1200px;padding-left:40px;padding-right:40px}.col[style*="padding:0"]{max-width:none}
h1{font-size:112px;line-height:1.05;margin:20px 0 28px}.hero.mos{height:62vh;min-height:460px;grid-template-columns:1fr 1fr 1fr;grid-template-rows:1fr}.hero.mos>:first-child{grid-row:auto}
.vt{left:40px;font-size:44px}.hb{padding:18px 40px;font-size:18px}.mood{padding-top:36px}.mood .chips{gap:12px}
.mapc{max-width:720px;margin:40px auto 0}
.wall{display:flex;flex-wrap:wrap}.wall .tile{flex:1 0 150px;height:180px;aspect-ratio:auto!important}
.cards2{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:48px}.cards2 .card{padding:20px 0 0;border-bottom:0;border-top:4px solid var(--ink)}.cards2 .strip{white-space:normal}
""", js="""var mc=el('div','mapc');mc.append(maphd,gp,nowl,map,leg);main.insertBefore(mc,main.firstChild);var c2=el('div','cards2');cards.forEach(function(c){c2.append(c)});main.append(c2);""")

V["e"] = dict(name="左サイドバー目次", lead="左の柱にロゴ・エリア切替・I FEEL LIKE・40軒の目次を固定。写真の壁の代わりに目次で飛ぶ。右は地図と店カードだけ。",
 fit="2回目以降に来た人が、店名で直接飛びたい", css="""
.pc{padding-left:360px}.sb{position:fixed;left:0;top:0;bottom:0;width:360px;overflow-y:auto;padding:0 28px 40px;border-right:4px solid var(--ink);background:var(--bg);z-index:4}
.sb h1{font-size:46px;margin:14px 0 4px}.sb .areasw .hint{display:none}.sb .mood{padding:16px 0 0}.sb .mood .chips{gap:5px}.sb .mood button{min-height:66px;border-width:2px}.sb .mood button img{height:24px}
.ixh{margin:24px 0 6px;font:800 13px/1 Archivo,sans-serif;letter-spacing:.14em;text-transform:uppercase;border-top:4px solid var(--ink);padding-top:14px}
.ix{list-style:none;margin:0;padding:0}.ix a{display:grid;grid-template-columns:36px 1fr;column-gap:10px;padding:7px 0;border-bottom:1px solid #cfcac0;color:var(--ink);text-decoration:none}.ix a:hover{background:#fff}
.ix b{grid-row:1/3;font:900 24px/1 Archivo,sans-serif;font-stretch:62%;color:var(--red)}.ix .r b{color:var(--ink)}.ix span{font:800 14px/1.2 Archivo,sans-serif}.ix i{font:600 12px/1.3 Archivo,sans-serif;font-style:normal;color:var(--mu)}
.col{max-width:none;padding-left:48px;padding-right:48px}.col[style*="padding:0"]{padding:28px 48px 0!important}.hero.mos{height:440px}.col>section{display:none}
.mapwrap{display:grid;grid-template-columns:520px 1fr;gap:40px;align-items:end;margin-top:40px;padding-bottom:40px;border-bottom:4px solid var(--ink)}.mt2 .maphd{flex-direction:column;align-items:flex-start}.mt2 h2.map{font-size:56px}.mt2 .lg{flex-direction:column;gap:10px}
.card{display:grid;grid-template-columns:420px 1fr;grid-template-rows:repeat(8,auto) 1fr;column-gap:36px;padding:36px 0}.card>*{grid-column:2}.card>.car,.card>.ph,.card>.photo-wrap{grid-column:1;grid-row:1/-1;align-self:start}
.know .col,.crd{max-width:none;padding-left:48px;padding-right:48px}
""", js="""var sb=el('aside','sb');sb.append($('.top',head),$('h1',head),mood);head.style.display='none';
var h=el('p','ixh');h.textContent='Index · 40 places';var ix=el('ol','ix');
$$('.tile').forEach(function(t){var li=document.createElement('li');if(t.classList.contains('r'))li.className='r';li.innerHTML='<a href="'+t.getAttribute('href')+'"><b>'+t.querySelector('.no').textContent+'</b><span>'+t.querySelector('.tn').textContent+'</span><i>'+t.querySelector('.tt').textContent+'</i></a>';ix.append(li)});
sb.append(h,ix);document.body.prepend(sb);
var mw=el('div','mapwrap'),mt=el('div','mt2');mt.append(maphd,gp,nowl,leg);mw.append(map,mt);main.insertBefore(mw,main.firstChild);""")


def build():
    src = SRC.read_text().replace('"../', '"' + LIVE)
    for k, v in V.items():
        css = '<style id="pc">@media(min-width:1024px){' + v["css"] + "}</style>"
        js = '<script id="pcjs">' + (COMMON_JS % v["js"]) + "</script>"
        out = src.replace("</head>", css + "</head>", 1)
        i = out.rfind("</body>")
        out = out[:i] + js + out[i:]
        d = ROOT / k
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(out)


if __name__ == "__main__":
    build()
    print("built", list(V))
