# 從 game.html 產生 GitHub Pages / App 版的 www/index.html（用文字錨點，不依賴行號）
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
HEAD='''<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<meta name="apple-mobile-web-app-title" content="怪誕深淵">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<script src="firebase-config.js"></script>
'''
SW='''<script>
// 安裝成 App（PWA）後離線也能玩：註冊 service worker 快取遊戲檔案
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')&&!window.Capacitor){window.addEventListener('load',()=>{navigator.serviceWorker.register('sw.js').catch(()=>{})})}
</script>
'''
assert s.count('</style>')==1 and s.count('</body>')==1
s=s.replace('</style>\n','</style>\n'+HEAD,1)
a='if(inFrame){ACT.export();return}';assert s.count(a)==1
s=s.replace(a,'if(inFrame||window.Capacitor){ACT.export();return}')
s=s.replace('</body>',SW+'</body>')
open(dst,'w',encoding='utf-8').write(s);print('built',dst)
