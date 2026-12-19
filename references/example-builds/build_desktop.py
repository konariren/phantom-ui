import re,base64,io,sys
from PIL import Image
U='/home/claude/phantom-ui/'
def build(tpl,out):
    t=open(tpl).read(); css=open(U+'assets/phantom.css').read(); js=open(U+'scripts/ransom.js').read()
    css=re.sub(r'url\(\.\./fonts/([^)]+)\)',lambda m:'url(data:font/ttf;base64,'+base64.b64encode(open(U+'assets/fonts/'+m.group(1),'rb').read()).decode()+')',css)
    lim={'poses':900,'party':620,'ui':700,'products':420}
    def uri(p):
        im=Image.open(U+'assets/'+p); n=lim[p.split('/')[0]]; im.thumbnail((n,n)); b=io.BytesIO(); im.save(b,'PNG',optimize=True)
        return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    c={}; t=t.replace('{{CSS}}',css).replace('{{JS}}',js)
    t=re.sub(r"\{\{IMG:(party/[^}]+)\}\}",lambda m:"'"+c.setdefault(m.group(1),uri(m.group(1)))+"'",t)
    t=re.sub(r"\{\{IMG:([^}]+)\}\}",lambda m:c.setdefault(m.group(1),uri(m.group(1))),t)
    open(out,'w').write(t); print(out,round(len(t)/1e6,2),'MB')
build('/home/claude/build/tpl.html','/mnt/user-data/outputs/crew.html')
build('/home/claude/build/cart.html','/mnt/user-data/outputs/cart.html')
