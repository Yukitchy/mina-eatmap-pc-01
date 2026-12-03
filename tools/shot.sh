#!/bin/zsh
# 各案をヘッドレスChromeで撮る（PC 1280x800：1画面目＋スクロール後の2枚）
cd "${0:A:h}/.."
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
snap(){ "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=$2 --virtual-time-budget=20000 --screenshot="$3" "$1" 2>/dev/null }
typeset -A AT; AT=(a '#p1' b '#p1' c '.grid' d '.col>section' e '#p1')
(( $# )) || set -- a b c d e
for k in $@; do
  snap "file://$PWD/$k/index.html" 1280,800 shots/$k-top.png
  python3 - "$k" "${AT[$k]}" <<'PY'
import sys;k,sel=sys.argv[1:]
s=open(f'{k}/index.html').read()
js="<script>addEventListener('load',function(){setTimeout(function(){var e=document.querySelector('%s');document.body.style.marginTop=(24-e.getBoundingClientRect().top)+'px'},1500)})</script>"%sel
i=s.rfind('</body>');open(f'{k}/_shot.html','w').write(s[:i]+js+s[i:])
PY
  snap "file://$PWD/$k/_shot.html" 1280,800 shots/$k-mid.png
  mv $k/_shot.html /tmp/mina_shot_$k.html
done
