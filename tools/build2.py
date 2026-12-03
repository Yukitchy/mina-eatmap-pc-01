#!/usr/bin/env python3
"""第2弾: 案5「左サイドバー目次」を土台に、サイドバーへ地図を入れた5案（s1〜s5）。
本番の写しに min-width:1024px の上書きだけ足す。スマホ幅は今のページのまま。"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import ROOT, SRC, LIVE, COMMON_JS

# 5案共通: 右の本文（写真ヒーロー＋店カード）と、サイドバーの部品
BASE_CSS = """
.pc{padding-left:var(--sw)}.sb{position:fixed;left:0;top:0;bottom:0;width:var(--sw);overflow-y:auto;padding:0 24px 32px;border-right:4px solid var(--ink);background:var(--bg);z-index:4}
.sb h1{font-size:40px;margin:12px 0 0}.sb h1 em{transform:none!important;font-size:1em!important;margin-right:0!important;display:inline!important}.sb .areasw .hint{display:none}
.sb .mood{padding:18px 0 0}.sb .mood .chips{gap:5px}.sb .mood button{min-height:60px;border-width:2px}.sb .mood button img{height:22px}
.mapbox .maphd{margin:18px 0 8px;padding-top:12px;border-top:4px solid var(--ink)}.mapbox h2.map{font-size:26px;line-height:1}.mapbox #map{border-width:3px}
.mapbox .lg{flex-wrap:wrap;gap:4px 12px;margin-top:8px;font-size:12px}.mapbox .nowlist{font-size:13px;margin:0 0 8px}
.ixh{margin:22px 0 4px;font:800 13px/1 Archivo,sans-serif;letter-spacing:.14em;text-transform:uppercase;border-top:4px solid var(--ink);padding-top:14px}
.ix{list-style:none;margin:0;padding:0}.ix a{display:grid;grid-template-columns:34px 1fr;column-gap:10px;padding:7px 4px;border-bottom:1px solid #cfcac0;color:var(--ink);text-decoration:none}
.ix a:hover,.ix li.cur a{background:#fff}.ix li.cur a{box-shadow:inset 4px 0 0 var(--red);padding-left:10px}
.ix b{grid-row:1/3;font:900 24px/1 Archivo,sans-serif;font-stretch:62%;color:var(--red)}.ix .r b{color:var(--ink)}.ix span{font:800 14px/1.2 Archivo,sans-serif}.ix i{font:600 12px/1.3 Archivo,sans-serif;font-style:normal;color:var(--mu)}
.col{max-width:none;padding-left:48px;padding-right:48px}.col[style*="padding:0"]{padding:28px 48px 0!important}.hero.mos{height:420px}.col>section{display:none}
.card{display:grid;grid-template-columns:var(--ph,400px) 1fr;grid-template-rows:repeat(8,auto) 1fr;column-gap:36px;padding:36px 0}.card>*{grid-column:2}.card>.car,.card>.ph,.card>.photo-wrap{grid-column:1;grid-row:1/-1;align-self:start}
.know .col,.crd{max-width:none;padding-left:48px;padding-right:48px}
"""

BASE_JS = r"""var sb=el('aside','sb');sb.append($('.top',head),$('h1',head));head.style.display='none';gp.style.display='none';
var mb=el('div','mapbox');mb.append(maphd,nowl,map,leg);var svg=$('#map',map);
var T={};$$('.tile').forEach(function(t){var n=t.getAttribute('href').slice(2);T[n]={n:n,r:t.classList.contains('r'),k:t.dataset.k||'',no:t.querySelector('.no').textContent,nm:t.querySelector('.tn').textContent,tt:t.querySelector('.tt').textContent,img:t.querySelector('img').getAttribute('src')}});
function mkIx(){var h=el('p','ixh');h.textContent='Index · 40 places';var ix=el('ol','ix');Object.keys(T).forEach(function(n){var t=T[n],li=document.createElement('li');li.dataset.n=n;li.dataset.k=t.k;if(t.r)li.className='r';
 li.innerHTML='<a href="#p'+n+'"><b>'+t.no+'</b><span>'+t.nm+'</span><i>'+t.tt+'</i></a>';li.addEventListener('mouseenter',function(){hl(n)});ix.append(li)});ix.addEventListener('mouseleave',function(){hl(cur)});return [h,ix]}
var cur=null;function pin(n){return svg.querySelector('.pin[data-n="'+n+'"]')}
function hl(n){$$('.pin.on',svg).forEach(function(p){p.classList.remove('on')});var p=n&&pin(n);if(p){p.classList.add('on');p.parentNode.appendChild(p)}}
function go(n){var c=document.getElementById('p'+n);if(!c)return;c.scrollIntoView({behavior:'smooth',block:'start'});c.classList.add('hit');setTimeout(function(){c.classList.remove('hit')},1600)}
svg.addEventListener('click',function(ev){var a=ev.target.closest('.pin');if(!a)return;ev.preventDefault();ev.stopImmediatePropagation();go(a.dataset.n)},true);
function onPin(f){$$('.pin',svg).forEach(function(p){p.addEventListener('mouseenter',function(){f(p.dataset.n)})})}
function fit(){dispatchEvent(new Event('resize'))}
%s
document.body.prepend(sb);fit();setTimeout(fit,300);"""

V = {}
V["s1"] = dict(name="地図が柱の頭", lead="サイドバーの上から順に、ロゴ→地図→I FEEL LIKE→目次。柱ごとスクロールする。案5の並びに地図を1枚差し込んだだけで、いちばん素直。",
 fit="まず地図で街の形をつかんでから、目次で店を選ぶ", link="目次の行に触れると、地図の同じ番号のピンに店名が出る。ピンを押すと右の店へ飛ぶ。",
 css="--sw:400px", extra="", js="sb.append(mb,mood);sb.append.apply(sb,mkIx());")

V["s2"] = dict(name="地図は止まる・目次だけ流れる", lead="サイドバーを上下に分割。上の地図は動かず、下の目次だけが中でスクロールする。どこまで読んでも地図が見えている。",
 fit="地図を常に見ながら店を探す（旅行者の本命用途）", link="目次の行に触れると地図のピンに店名が出る。目次をいくら流しても、地図は画面から消えない。",
 css="--sw:360px", extra="""
.sb{display:flex;flex-direction:column;overflow:hidden;padding-bottom:0}.sb>*{flex:none}.sb h1{font-size:34px}
.sb .mood{padding-top:10px}.sb .mood button{min-height:48px}.sb .mood button img{height:18px}.sb .mood .chips small{display:none}
.sb h1{font-size:28px!important;margin-top:8px}.sb .mood{padding-top:8px}.sb .mood>p,.sb .mood>h2{margin-bottom:4px}.sb .mood button{min-height:40px;flex-direction:row;gap:4px}
.mapbox .maphd{margin-top:10px;padding-top:8px}.mapbox h2.map{font-size:20px}.mapbox .lg{display:none}.sb .ix i{display:none}.sb .ix{display:grid;grid-template-columns:1fr 1fr;column-gap:12px;align-content:start}.sb .ix a{grid-template-columns:24px 1fr;column-gap:6px;padding:5px 2px;align-items:center}.sb .ix b{grid-row:auto;font-size:20px}.sb .ix span{font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ixh{margin-top:14px}.sb .ix{flex:1;min-height:0;overflow-y:auto;margin:0 -24px;padding:0 24px 24px}""",
 js="var x=mkIx();sb.append(mood,mb,x[0],x[1]);")

V["s3"] = dict(name="読んでいる店が地図で光る", lead="案2の二段構えに、右のスクロールとの連動を足した。右で読んでいる店のピンが地図で名札つきになり、地図の下の帯にも番号と店名が出る。",
 fit="地図を見ながら上から順に読み進める（「この店どこ？」を手を使わずに解決）", link="右の店カードが画面に入ると、地図のピン・地図下の帯・目次の行の3か所が同時にその店を指す。",
 css="--sw:360px", extra="""
.sb{display:flex;flex-direction:column;overflow:hidden;padding-bottom:0}.sb>*{flex:none}.sb h1{font-size:34px}
.sb .mood{padding-top:10px}.sb .mood button{min-height:48px}.sb .mood button img{height:18px}.sb .mood .chips small{display:none}
.sb h1{font-size:28px!important;margin-top:8px}.sb .mood{padding-top:8px}.sb .mood>p,.sb .mood>h2{margin-bottom:4px}.sb .mood button{min-height:40px;flex-direction:row;gap:4px}
.mapbox .maphd{margin-top:10px;padding-top:8px}.mapbox h2.map{font-size:20px}.mapbox .lg{display:none}.sb .ix i{display:none}.sb .ix{display:grid;grid-template-columns:1fr 1fr;column-gap:12px;align-content:start}.sb .ix a{grid-template-columns:24px 1fr;column-gap:6px;padding:5px 2px;align-items:center}.sb .ix b{grid-row:auto;font-size:20px}.sb .ix span{font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ixh{margin-top:0}.sb .ix{flex:1;min-height:0;overflow-y:auto;margin:0 -24px;padding:0 24px 24px}
.nowr{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:10px;margin:8px 0 0;background:var(--ink);color:#fff;padding:8px 12px;font:800 14px/1.2 Archivo,sans-serif}
.nowr b{font:900 26px/1 Archivo,sans-serif;font-stretch:62%;color:#7fd39a}.nowr small{display:block;font:600 11px/1.2 Archivo;letter-spacing:.12em;text-transform:uppercase;color:#bdb9b0}""",
 js=r"""var x=mkIx(),ix=x[1],nr=el('p','nowr');nr.innerHTML='<b>01</b><span><small>Reading now</small><em style="font-style:normal"></em></span>';sb.append(mood,mb,nr,x[0],ix);
function setCur(n){if(n===cur)return;cur=n;hl(n);var t=T[n];nr.querySelector('b').textContent=t.no;nr.querySelector('em').textContent=t.nm;
 $$('li.cur',ix).forEach(function(l){l.classList.remove('cur')});var li=ix.querySelector('li[data-n="'+n+'"]');if(li){li.classList.add('cur');var y=li.offsetTop-ix.offsetTop-ix.clientHeight/2+li.offsetHeight/2;ix.scrollTo({top:y,behavior:'smooth'})}}
function pick(){var best=null;cards.forEach(function(c){if(c.classList.contains('mf'))return;var r=c.getBoundingClientRect();if(r.top<innerHeight*.45&&r.bottom>innerHeight*.2)best=c.id.slice(1)});if(best)setCur(best)}
addEventListener('scroll',pick,{passive:true});var io=new IntersectionObserver(pick,{threshold:[0,.25,.5,.75,1]});cards.forEach(function(c){io.observe(c)});setCur('1');""")

V["s4"] = dict(name="地図が柱いっぱい・目次は番号盤", lead="サイドバーを520pxに広げ、地図を柱の幅いっぱいに大きく置く。店名の目次はやめて、地図の下に1〜40の番号盤を置く。右の店カードは写真を少し小さくして受ける。",
 fit="地図そのものを目次として使う（番号と写真ピンで選ぶ）", link="番号に触れると地図でその店の名札が出る。押すと右の店へ飛ぶ。店名は地図の名札で確かめる。",
 css="--sw:520px;--ph:300px", extra="""
.sb h1{font-size:44px}.mapbox h2.map{font-size:30px}
.nb{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;margin-top:16px;padding-top:14px;border-top:4px solid var(--ink)}
.nb a{display:block;text-align:center;padding:6px 0;background:var(--red);color:#fff;text-decoration:none;font:900 18px/1 Archivo,sans-serif;font-stretch:62%}.nb a.r{background:var(--ink)}.nb a.u{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}.nb a:hover{outline:3px solid var(--ink);outline-offset:1px}
.card .big{font-size:64px}""",
 js=r"""var nb=el('div','nb');Object.keys(T).forEach(function(n){var t=T[n],a=document.createElement('a');a.href='#p'+n;a.textContent=t.no;a.title=t.nm+' — '+t.tt;a.dataset.k=t.k;if(t.r)a.className='r';else if(+n>14)a.className='u';
 a.addEventListener('mouseenter',function(){hl(n)});nb.append(a)});nb.addEventListener('mouseleave',function(){hl(null)});sb.append(mb,nb,mood);""")

V["s5"] = dict(name="地図＋写真プレビュー", lead="上下二段の上側を「地図＋1軒ぶんの写真プレビュー」にした。ピンや目次の行に触れるたびに、地図の下に写真・店名・料理が出る。押せば右の店へ飛ぶ。",
 fit="写真で決めたい人が、地図と目次を行き来しながら比べる", link="ピンか目次の行に触れる → 地図の下のプレビュー（写真・店名・料理）が入れ替わる。押すと右の店カードへ。",
 css="--sw:360px", extra="""
.sb{display:flex;flex-direction:column;overflow:hidden;padding-bottom:0}.sb>*{flex:none}.sb h1{font-size:34px}
.sb .mood{padding-top:10px}.sb .mood button{min-height:48px}.sb .mood button img{height:18px}.sb .mood .chips small{display:none}
.sb h1{font-size:28px!important;margin-top:8px}.sb .mood{padding-top:8px}.sb .mood>p,.sb .mood>h2{margin-bottom:4px}.sb .mood button{min-height:40px;flex-direction:row;gap:4px}
.mapbox .maphd{margin-top:10px;padding-top:8px}.mapbox h2.map{font-size:20px}.mapbox .lg{display:none}.sb .ix i{display:none}.sb .ix{display:grid;grid-template-columns:1fr 1fr;column-gap:12px;align-content:start}.sb .ix a{grid-template-columns:24px 1fr;column-gap:6px;padding:5px 2px;align-items:center}.sb .ix b{grid-row:auto;font-size:20px}.sb .ix span{font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ixh{margin-top:12px}.sb .ix{flex:1;min-height:0;overflow-y:auto;margin:0 -24px;padding:0 24px 24px}
.mapbox{position:relative}.pv{position:absolute;left:10px;right:56px;bottom:10px;z-index:3;display:grid;grid-template-columns:84px 1fr;gap:10px;border:3px solid var(--ink);background:#fff;color:var(--ink);text-decoration:none}
.pv img{width:84px;height:58px;object-fit:cover;display:block}.pv div{padding:6px 6px 6px 0;min-width:0}.pv b{font:900 22px/1 Archivo,sans-serif;font-stretch:62%;color:var(--red)}
.pv span{display:block;font:800 15px/1.2 Archivo,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}.pv i{font:600 12px/1.3 Archivo;font-style:normal;color:var(--mu)}""",
 js=r"""var x=mkIx(),pv=el('a','pv');pv.innerHTML='<img alt="" referrerpolicy="no-referrer"><div><b></b><span></span><i></i></div>';mb.append(pv);sb.append(mood,mb,x[0],x[1]);
function show(n){var t=T[n];pv.href='#p'+n;pv.querySelector('img').src=t.img;pv.querySelector('b').textContent=t.no;pv.querySelector('span').textContent=t.nm;pv.querySelector('i').textContent=t.tt;$$('.ix li.cur',sb).forEach(function(l){l.classList.remove('cur')});var li=$('.ix li[data-n="'+n+'"]',sb);if(li)li.classList.add('cur')}
$$('.ix li',sb).forEach(function(li){li.addEventListener('mouseenter',function(){show(li.dataset.n)})});onPin(function(n){show(n);hl(n)});show('1');""")


def build():
    src = SRC.read_text().replace('"../', '"' + LIVE)
    for k, v in V.items():
        css = '<style id="pc">@media(min-width:1024px){.pc{' + v["css"] + "}" + BASE_CSS + v["extra"] + "}</style>"
        js = '<script id="pcjs">' + (COMMON_JS % (BASE_JS % v["js"])) + "</script>"
        out = src.replace("</head>", css + "</head>", 1)
        i = out.rfind("</body>")
        out = out[:i] + js + out[i:]
        (ROOT / k).mkdir(exist_ok=True)
        (ROOT / k / "index.html").write_text(out)


if __name__ == "__main__":
    build()
    print("built", list(V))
