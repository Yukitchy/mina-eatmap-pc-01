#!/bin/zsh
# 各案をヘッドレスChromeで撮る（PC 1280x800：1画面目＋スクロール後の2枚）。地図の初回演出は撮影前に「1×」で止める
cd "${0:A:h}/.."
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
snap(){ "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=$2 --virtual-time-budget=20000 --screenshot="$3" "$1" 2>/dev/null }
typeset -A AT; AT=(a '#p1' b '#p1' c '.grid' d '.col>section' e '#p1' s1 '#p1' s2 '#p1' s3 '#p6' s4 '#p1' s5 '#p1')
(( $# )) || set -- a b c d e
for k in $@; do for t in top mid; do
  python3 - "$k" "$( [[ $t == mid ]] && echo ${AT[$k]} )" <<'PY'
import sys;k,sel=sys.argv[1:]
s=open(f'{k}/index.html').read()
js="<script>addEventListener('load',function(){setTimeout(function(){var m=document.querySelector('#map');m&&m.dispatchEvent(new MouseEvent('mousedown',{bubbles:true}));dispatchEvent(new MouseEvent('mouseup'));var r=document.querySelector('.mz [data-z=reset]');r&&!r.hidden&&r.click();var e=%s;if(e){document.body.style.marginTop=(24-e.getBoundingClientRect().top)+'px';dispatchEvent(new Event('scroll'))}},1500)})</script>"%(f"document.querySelector('{sel}')" if sel else "null")
i=s.rfind('</body>');open(f'{k}/_shot.html','w').write(s[:i]+js+s[i:])
PY
  snap "file://$PWD/$k/_shot.html" 1280,800 shots/$k-$t.png
  mv $k/_shot.html /tmp/mina_shot_$k.html
done; done
