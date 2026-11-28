import re,base64,io,sys,os,glob
from PIL import Image
U='/home/claude/phantom-ui/'
css=open(U+'assets/phantom.css').read()+open(U+'assets/mobile.css').read()
css=re.sub(r'url\(\.\./fonts/([^)]+)\)',lambda m:'url(data:font/ttf;base64,'+base64.b64encode(open(U+'assets/fonts/'+m.group(1),'rb').read()).decode()+')',css)
js=open(U+'scripts/ransom.js').read()+open(U+'assets/mobile.js').read()
LIM={'poses':650,'party':420,'ui':500,'products':400}
def uri(p):
    im=Image.open(U+'assets/'+p); n=LIM[p.split('/')[0]]; im.thumbnail((n,n))
    b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
TOPR={'profile':'<a href="#" aria-label="Profile"><img class="i" src="{{IMG:ui/icon-profile.png}}" alt=""></a>','chip':'<a class="btn btn-chip" href="#">Sing In</a>','none':'<span style="width:38px"></span>'}
COOKIE='<div class="cookie" id="cookie"><span>we don’t need your cookies, but actually we do</span><button class="allow" onclick="cookie.hidden=true">allow cookies</button><button class="manage" onclick="cookie.hidden=true">manage cookies</button></div>'
def build(name,title,extra,body,script):
    top='<header class="m-top"><button class="m-burger" aria-label="Open menu" data-open="{{IMG:ui/icon-burger-open.png}}"><img class="i" src="{{IMG:ui/icon-burger.png}}" alt=""></button><img class="logo" src="{{IMG:ui/logo-mask.png}}" alt="Phantom Thieves">TOPR</header>'
    for k,v in TOPR.items(): body=body.replace('{{TOP:'+k+'}}',top.replace('TOPR',v))
    body=body.replace('{{COOKIE}}',COOKIE)
    h='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="color-scheme" content="dark"><title>'+title+'</title><style>'+css+extra+'</style></head><body><div class="phone m">'+body+'</div><script>'+js+script+'</script></body></html>'
    c={}; h=re.sub(r"\{\{IMG:([^}]+)\}\}",lambda m:c.setdefault(m.group(1),uri(m.group(1))),h)
    open('/mnt/user-data/outputs/'+name,'w').write(h); print(name,round(len(h)/1e6,2),'MB')
