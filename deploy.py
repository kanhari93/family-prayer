"""Copy the built app into the site folder, adding home-screen and offline support."""
import re, shutil
src = open('/home/claude/wr/index.html', encoding='utf-8').read()
head = ('<link rel="manifest" href="manifest.webmanifest">'
        '<link rel="apple-touch-icon" href="apple-touch-icon.png">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="Family Prayer">'
        '<meta name="theme-color" content="#faf8f3">')
reg = ('<script>if("serviceWorker" in navigator){addEventListener("load",()=>'
       'navigator.serviceWorker.register("sw.js").catch(()=>{}))}</script>')
assert '</head>' in src and '</body>' in src
out = src.replace('</head>', head + '</head>', 1)
i = out.rindex('</body>'); out = out[:i] + reg + out[i:]
open('/home/claude/fp/site/index.html', 'w', encoding='utf-8').write(out)
print('site/index.html', len(out))
