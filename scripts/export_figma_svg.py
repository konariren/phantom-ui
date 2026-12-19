#!/usr/bin/env python3
"""Export phantom-ui HTML pages as clean, layered SVGs for Figma (and Inkscape/Illustrator).
Usage: python3 export_figma_svg.py OUT_DIR page.html:mobile page2.html:desktop ...

Unlike a PDF->SVG conversion this walks the real DOM layout in headless Chromium and writes:
  - one <g> per meaningful element, named from its id/class/text (Figma uses the id as the layer name)
  - live <text> (fonts: "Persona 5 Menu Font Prototype" and "p5hatty" - install them in Figma)
  - ransom titles as three named text layers: halo / tile / letters
  - slanted slabs as <polygon>, rounded cards as <path>, images as <image> named after the asset (pose-02, logo-mask...)
  - CSS rotation/scale/translate preserved as transform matrices on the layer
Needs Python Playwright + Chromium (PLAYWRIGHT_BROWSERS_PATH) and Pillow. Run from anywhere; paths resolve relative to this skill."""
import os, sys, re, io, json, base64
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(SKILL, 'assets')
SIZES = {'mobile': (390, 844), 'desktop': (1440, 900)}
LIMS = {'mobile': {'poses': 650, 'party': 420, 'ui': 500, 'products': 400},
        'desktop': {'poses': 900, 'party': 620, 'ui': 700, 'products': 420}}
MENU, HATTY = 'Persona 5 Menu Font Prototype', 'p5hatty'

def fp(s):  # cheap fingerprint of a data URI (must match the JS one)
    return f"{len(s)}:{s[100:140]}:{s[len(s)>>1:(len(s)>>1)+40]}:{s[-60:-30]}"

def asset_names():
    """fingerprint of every asset data URI (both size variants) -> layer name"""
    out = {}
    for kind, lims in LIMS.items():
        for sub, n in lims.items():
            d = os.path.join(A, sub)
            for f in sorted(os.listdir(d)):
                im = Image.open(os.path.join(d, f)); im.thumbnail((n, n))
                b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
                out[fp('data:image/png;base64,' + base64.b64encode(b.getvalue()).decode())] = os.path.splitext(f)[0]
    return out

def css_pin(vh):
    return (f".phone{{min-height:{vh}px!important}} .stage{{min-height:0!important}} .hero{{min-height:{vh}px!important}} "
            f".cart{{min-height:{vh}px!important}} .land{{height:{vh-60}px!important;min-height:0!important}} "
            ".bar{position:static!important} .tabs{flex-wrap:wrap!important;overflow:visible!important}")

JS = r'''
(cfg)=>{
const W=cfg.W,H=cfg.H,NAMES=cfg.names;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const num=v=>Math.round(v*100)/100, px=v=>parseFloat(v)||0;
const used={};
const uid=b=>{b=(b||'layer').toString().replace(/[^A-Za-z0-9_.-]+/g,'-').replace(/^-+|-+$/g,'').slice(0,44)||'layer';if(/^[0-9.-]/.test(b))b='l-'+b;used[b]=(used[b]||0)+1;return used[b]>1?b+'-'+used[b]:b;};
const slug=s=>s.trim().split(/\s+/).slice(0,4).join('-');
const fpf=s=>s.length+':'+s.slice(100,140)+':'+s.slice(s.length>>1,(s.length>>1)+40)+':'+s.slice(-60,-30);
const defs=[],imgs=[];let nId=0;
// 1) remember transforms, then neutralise them so layout boxes are untransformed
const T=new Map();
document.querySelectorAll('body, body *').forEach(el=>{const c=getComputedStyle(el);
  if(c.transform!=='none'||c.rotate!=='none'||c.scale!=='none'||c.translate!=='none')T.set(el,{t:c.transform,r:c.rotate,s:c.scale,tr:c.translate,o:c.transformOrigin});});
const st=document.createElement('style');st.textContent='*,*::before,*::after{transform:none!important;rotate:none!important;scale:none!important;translate:none!important}';document.head.appendChild(st);
const R=el=>el.getBoundingClientRect();
const col=c=>{const m=c&&c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);return{rgb:`rgb(${p[0]},${p[1]},${p[2]})`,a:p.length>3?p[3]:1};};
const fa=(c,n='fill')=>c?`${n}="${c.rgb}"${c.a<1?` ${n}-opacity="${num(c.a)}"`:''}`:`${n}="none"`;
const splitTop=(s,sep)=>{const out=[];let d=0,cur='';for(const ch of s){if(ch==='(')d++;if(ch===')')d--;if(ch===sep&&d===0){out.push(cur);cur='';}else cur+=ch;}if(cur.trim())out.push(cur);return out;};
const splitSp=s=>{const out=[];let d=0,cur='';for(const ch of s.trim()){if(ch==='(')d++;if(ch===')')d--;if(/\s/.test(ch)&&d===0){if(cur)out.push(cur);cur='';}else cur+=ch;}if(cur)out.push(cur);return out;};
const lenv=(t,base)=>{try{const e=t.trim().replace(/calc/g,'').replace(/(-?\d*\.?\d+)%/g,(m,n)=>'('+(parseFloat(n)*base/100)+')').replace(/px/g,'');if(!/^[0-9+\-*\/(). eE]+$/.test(e))return 0;return Function('return ('+e+')')();}catch(e){return 0;}};
const famName=f=>{const n=f.split(',')[0].replace(/["']/g,'').trim();return "'"+(n==='P5 Menu'?cfg.menu:n==='P5 Hatty'?cfg.hatty:n)+"'";};
const FMc={};
function fmet(cs){const k=cs.fontFamily+cs.fontSize+cs.fontWeight;if(FMc[k])return FMc[k];const d=document.createElement('div');
  d.style.cssText=`position:absolute;left:0;top:0;white-space:nowrap;line-height:normal;font-family:${cs.fontFamily};font-size:${cs.fontSize};font-weight:${cs.fontWeight};letter-spacing:normal`;
  d.innerHTML='<span>Hg</span><i style="display:inline-block;width:0;height:0"></i>';document.body.appendChild(d);
  const s=d.firstChild.getBoundingClientRect(),i=d.lastChild.getBoundingClientRect();const o={asc:i.bottom-s.top,h:s.height};d.remove();return FMc[k]=o;}
function lines(node){const s=node.textContent,r=document.createRange(),out=[];let cur=null;
  for(let i=0;i<s.length;i++){r.setStart(node,i);r.setEnd(node,i+1);const rc=r.getClientRects()[0];if(!rc)continue;if(rc.width===0&&/\s/.test(s[i]))continue;
    if(!cur||Math.abs(rc.top-cur.top)>cur.h*0.6){cur={top:rc.top,h:rc.height,left:rc.left,txt:''};out.push(cur);}cur.txt+=s[i];}
  out.forEach(l=>{l.txt=l.txt.replace(/\s+/g,' ').replace(/\s+$/,'');});return out.filter(l=>l.txt.trim());}
function textSVG(ls,cs,name,deco){const f=fmet(cs),fam=famName(cs.fontFamily),c=col(cs.color);
  const ls_=cs.letterSpacing==='normal'?0:px(cs.letterSpacing),ws=cs.wordSpacing==='normal'?0:px(cs.wordSpacing);
  const sw=px(cs.getPropertyValue('-webkit-text-stroke-width')),sc=col(cs.getPropertyValue('-webkit-text-stroke-color'));
  const dl=(deco||cs.textDecorationLine||'').includes('underline');
  return ls.map(l=>`<text id="${uid(name)}" xml:space="preserve" x="${num(l.left)}" y="${num(l.top+f.asc)}" font-family="${esc(fam)}" font-size="${num(px(cs.fontSize))}" font-weight="${cs.fontWeight}" ${fa(c)}`+
    (ls_?` letter-spacing="${num(ls_)}"`:'')+(ws?` word-spacing="${num(ws)}"`:'')+(sw>0&&sc?` ${fa(sc,'stroke')} stroke-width="${num(sw)}" stroke-linejoin="round" paint-order="stroke fill"`:'')+(dl?' text-decoration="underline"':'')+`>${esc(l.txt)}</text>`).join('');}
function ownM(el,r){const t=T.get(el);if(!t)return null;const o=t.o.split(' ').map(parseFloat),ox=r.left+o[0],oy=r.top+o[1];const m=new DOMMatrix();m.translateSelf(ox,oy);
  if(t.tr!=='none'){const p=t.tr.split(' ');const f=(v,b)=>v.endsWith('%')?parseFloat(v)*b/100:parseFloat(v);m.translateSelf(f(p[0],r.width),p[1]?f(p[1],r.height):0);}
  if(t.r!=='none'){const ps=t.r.split(' '),a=ps[ps.length-1];let d=parseFloat(a);if(a.endsWith('rad'))d=d*180/Math.PI;else if(a.endsWith('turn'))d*=360;m.rotateSelf(d);}
  if(t.s!=='none'){const p=t.s.split(' ').map(parseFloat);m.scaleSelf(p[0],p.length>1?p[1]:p[0]);}
  if(t.t!=='none')m.multiplySelf(new DOMMatrix(t.t));m.translateSelf(-ox,-oy);
  return `matrix(${num(m.a)} ${num(m.b)} ${num(m.c)} ${num(m.d)} ${num(m.e)} ${num(m.f)})`;}
function radii(x,y,w,h,s,inset){const g=k=>{const v=s.getPropertyValue('border-'+k+'-radius').split(' ');const f=(q,b)=>q.endsWith('%')?parseFloat(q)*b/100:parseFloat(q);return[Math.max(0,f(v[0],w)-inset),Math.max(0,f((v[1]||v[0]),h)-inset)];};
  const r4=['top-left','top-right','bottom-right','bottom-left'].map(g);const[a,b,c,d]=r4;
  const f=Math.min(1,w/((a[0]+b[0])||1e9),w/((d[0]+c[0])||1e9),h/((a[1]+d[1])||1e9),h/((b[1]+c[1])||1e9));
  return f<1?r4.map(q=>[q[0]*f,q[1]*f]):r4;}
function shape(x,y,w,h,s,attrs,inset=0){x+=inset;y+=inset;w-=2*inset;h-=2*inset;if(w<=0||h<=0)return'';const[tl,tr,br,bl]=radii(x,y,w,h,s,inset);
  if(!tl[0]&&!tl[1]&&!tr[0]&&!tr[1]&&!br[0]&&!br[1]&&!bl[0]&&!bl[1])return`<rect x="${num(x)}" y="${num(y)}" width="${num(w)}" height="${num(h)}" ${attrs}/>`;
  const d=`M${num(x+tl[0])} ${num(y)}H${num(x+w-tr[0])}A${num(tr[0])} ${num(tr[1])} 0 0 1 ${num(x+w)} ${num(y+tr[1])}V${num(y+h-br[1])}A${num(br[0])} ${num(br[1])} 0 0 1 ${num(x+w-br[0])} ${num(y+h)}H${num(x+bl[0])}A${num(bl[0])} ${num(bl[1])} 0 0 1 ${num(x)} ${num(y+h-bl[1])}V${num(y+tl[1])}A${num(tl[0])} ${num(tl[1])} 0 0 1 ${num(x+tl[0])} ${num(y)}Z`;
  return`<path d="${d}" ${attrs}/>`;}
function polyOf(s,x,y,w,h){const cp=s.clipPath;if(!cp||!cp.startsWith('polygon('))return null;
  return splitTop(cp.slice(8,-1),',').map(p=>{const q=splitSp(p);return[num(x+lenv(q[0],w)),num(y+lenv(q[1]||'0',h))];});}
const pts=p=>p.map(a=>a.join(',')).join(' ');
function pattern(bgi,s,x,y){const m=bgi.match(/url\("?(data:image\/svg\+xml,[^")]+)"?\)/);if(!m)return null;
  try{const svg=new DOMParser().parseFromString(decodeURIComponent(m[1].slice(m[1].indexOf(',')+1)),'image/svg+xml').documentElement;
  const bs=s.backgroundSize.split(' ').map(parseFloat),pw=bs[0]||px(svg.getAttribute('width')),ph=bs[1]||pw,vw=px(svg.getAttribute('width'))||pw,vh=px(svg.getAttribute('height'))||ph;
  const id='pat'+(++nId);defs.push(`<pattern id="${id}" patternUnits="userSpaceOnUse" width="${pw}" height="${ph}" patternTransform="translate(${num(x)} ${num(y)}) scale(${num(pw/vw)} ${num(ph/vh)})">${svg.innerHTML.replace(/ xmlns="[^"]*"/g,'')}</pattern>`);return id;}catch(e){return null;}}
function box(x,y,w,h,s,asPoly){let out='';
  const sh=s.boxShadow;if(sh&&sh!=='none'){splitTop(sh,',').reverse().forEach(z=>{if(/inset/.test(z))return;const c=col(z),n=(z.replace(/rgba?\([^)]*\)/,'').match(/-?[\d.]+px/g)||[]).map(parseFloat);
    const[dx,dy,bl,sp]=[n[0]||0,n[1]||0,n[2]||0,n[3]||0];if(c&&bl<=1&&(dx||dy||sp))out+=shape(x+dx-sp,y+dy-sp,w+2*sp,h+2*sp,s,fa(c));});}
  const poly=polyOf(s,x,y,w,h),bg=col(s.backgroundColor),bgi=s.backgroundImage;
  const fillShape=(f)=>asPoly&&poly?`<polygon points="${pts(poly)}" ${f}/>`:shape(x,y,w,h,s,f);
  if(bg&&bg.a>0)out+=fillShape(fa(bg));
  if(bgi&&bgi!=='none'&&bgi.includes('data:image/svg')){const id=pattern(bgi,s,x,y);if(id)out+=fillShape(`fill="url(#${id})"`);}
  const bw=px(s.borderTopWidth);if(bw>0&&s.borderTopStyle!=='none'&&px(s.borderLeftWidth)===bw&&px(s.borderRightWidth)===bw&&px(s.borderBottomWidth)===bw){const bc=col(s.borderTopColor);if(bc&&bc.a>0)out+=shape(x,y,w,h,s,`fill="none" ${fa(bc,'stroke')} stroke-width="${bw}"`,bw/2);}
  return{svg:out,poly:asPoly?null:poly};}
function clipDef(inner){const id='c'+(++nId);defs.push(`<clipPath id="${id}">${inner}</clipPath>`);return id;}
function zinfo(cs,el,i){const pos=cs.position!=='static';const ctx=pos||(el&&T.has(el))||cs.clipPath!=='none'||cs.filter!=='none'||parseFloat(cs.opacity)<1||cs.isolation==='isolate';
  const z=(pos&&cs.zIndex!=='auto')?parseInt(cs.zIndex):0;return{lvl:z<0?0:z>0?3:ctx?2:1,z,i};}
const SKIP=new Set(['SCRIPT','STYLE','LINK','META','TITLE','NOSCRIPT','TEMPLATE']);
function nameOf(el){const tag=el.tagName.toLowerCase();const t=(el.textContent||'').trim();
  if(tag==='img'){const n=NAMES[fpf(el.currentSrc||el.src||'')];return n||(el.alt?'img-'+slug(el.alt):[...el.classList][0]||'image');}
  if(el.id&&!/^f$|^e$|^u$|^p$/.test(el.id))return el.id;
  if(el.classList.contains('btn-chip'))return'chip-'+slug(t);
  if(el.classList.contains('btn'))return'button-'+slug(t);
  if(el.classList.contains('btn-wrap'))return'button-wrap-'+slug(t);
  const c=[...el.classList].filter(x=>!['m','stage','wide','pad-b','p5','phone','i','logo'].includes(x));
  if(tag==='input')return'input-'+(el.placeholder||el.id||'field');
  if(/^h[1-6]$/.test(tag))return tag+'-'+slug(t);
  if(tag==='p'||tag==='label'||tag==='output')return'text-'+slug(t);
  if(c.length)return c[0]+(el.classList.contains('item')?'-'+slug((el.querySelector('h3')||{textContent:''}).textContent):'');
  if(['header','main','section','aside','nav','footer','article','form','button','a'].includes(tag))return tag+(tag==='button'||tag==='a'?'-'+slug(t):'');
  if(el.classList.contains('logo'))return'logo';
  return null;}
function wrapG(inner,o){if(!inner)return'';if(!o.name&&!o.m&&!o.clip&&!o.op)return inner;
  return`<g${o.name?` id="${uid(o.name)}"`:''}${o.m?` transform="${o.m}"`:''}${o.clip?` clip-path="url(#${o.clip})"`:''}${o.op!==undefined&&o.op<1?` opacity="${num(o.op)}"`:''}>${inner}</g>`;}
function pseudoBox(el,which){const ps=getComputedStyle(el,which),c=ps.content;if(!c||c==='none'||c==='normal'||ps.display==='none'||parseFloat(ps.opacity)===0)return null;
  if(/^"./.test(c))return{ps,text:true};
  if(ps.position!=='absolute'&&ps.position!=='fixed')return null;
  let cb=el;while(cb&&getComputedStyle(cb).position==='static')cb=cb.parentElement;if(!cb)cb=document.documentElement;
  const r=R(cb),cc=getComputedStyle(cb);const x=r.left+px(cc.borderLeftWidth)+px(ps.left),y=r.top+px(cc.borderTopWidth)+px(ps.top),w=px(ps.width),h=px(ps.height);
  if(w<=0||h<=0)return null;const bgc=col(ps.backgroundColor);if(!bgc||bgc.a===0)return null;return{ps,x,y,w,h};}
function emitTitle(el,cs){const node=[...el.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());if(!node)return'';const ls=lines(node);const L=[];
  const names={'::before':'halo','::after':'tile'};
  for(const w of['::before','::after']){const ps=getComputedStyle(el,w);if(ps.content&&/^"./.test(ps.content)&&ps.display!=='none')L.push(textSVG(ls,ps,names[w]));}
  L.push(textSVG(ls,cs,'letters'));return`<g id="${uid('title-'+slug(node.textContent))}">${L.join('')}</g>`;}
function emitEl(el){if(SKIP.has(el.tagName))return'';const cs=getComputedStyle(el);
  if(cs.display==='none'||cs.visibility==='hidden'||el.hidden||parseFloat(cs.opacity)===0)return'';
  const r=R(el);if(el.classList.contains('p5'))return emitTitle(el,cs);
  const x=r.left,y=r.top,w=r.width,h=r.height;let kids=[],i=0;
  const b=pseudoBox(el,'::before');if(b)kids.push({k:'ps',b,which:'::before',...zinfo(b.ps,null,-1)});
  for(const n of el.childNodes){i++;
    if(n.nodeType===1){if(SKIP.has(n.tagName))continue;const c2=getComputedStyle(n);if(c2.display==='none')continue;kids.push({k:'el',n,...zinfo(c2,n,i)});}
    else if(n.nodeType===3&&n.textContent.trim())kids.push({k:'tx',n,lvl:1,z:0,i});}
  const a=pseudoBox(el,'::after');if(a)kids.push({k:'ps',b:a,which:'::after',...zinfo(a.ps,null,1e6)});
  kids.sort((p,q)=>p.lvl-q.lvl||p.z-q.z||p.i-q.i);
  let inner='';
  for(const k of kids){
    if(k.k==='el')inner+=emitEl(k.n);
    else if(k.k==='tx')inner+=textSVG(lines(k.n),cs,'text-'+slug(k.n.textContent));
    else if(!k.b.text){const bx=box(k.b.x,k.b.y,k.b.w,k.b.h,k.b.ps,true);inner+=wrapG(bx.svg,{name:'deco'+(k.which==='::before'?'-before':'-after')});}}
  const tag=el.tagName;
  if(tag==='IMG'&&(el.currentSrc||el.src)){const src=el.currentSrc||el.src;const idx=imgs.push(src)-1;const fit=cs.objectFit;const par=fit==='contain'?'xMidYMid meet':fit==='cover'?'xMidYMid slice':'none';
    let im=`<image x="${num(x)}" y="${num(y)}" width="${num(w)}" height="${num(h)}" preserveAspectRatio="${par}" xlink:href="@@I${idx}@@"/>`;
    const hasR=['top-left','top-right','bottom-right','bottom-left'].some(k=>px(cs.getPropertyValue('border-'+k+'-radius'))>0);
    if(hasR){const cid=clipDef(shape(x,y,w,h,cs,''));im=`<g clip-path="url(#${cid})">${im}</g>`;}
    inner=im+inner;}
  if((tag==='INPUT'||tag==='TEXTAREA')&&el.placeholder&&!el.value){const f=fmet(cs),pc=getComputedStyle(el,'::placeholder'),fam=famName(cs.fontFamily);
    const ty=y+(h-f.h)/2+f.asc,tx=x+px(cs.paddingLeft)+px(cs.borderLeftWidth);
    inner+=`<text id="${uid('placeholder')}" x="${num(tx)}" y="${num(ty)}" font-family="${esc(fam)}" font-size="${num(px(cs.fontSize))}" ${fa(col(pc.color))}>${esc(el.placeholder)}</text>`;}
  // overflow clipping of children
  const ox=['hidden','clip','auto','scroll'].includes(cs.overflowX),oy=['hidden','clip','auto','scroll'].includes(cs.overflowY);
  if((ox||oy)&&inner){const px0=ox?x:-1e5,pw=ox?w:2e5,py0=oy?y:-1e5,ph=oy?h:2e5;const cid=clipDef(`<rect x="${num(px0)}" y="${num(py0)}" width="${num(pw)}" height="${num(ph)}"/>`);inner=`<g clip-path="url(#${cid})">${inner}</g>`;}
  const leaf=inner==='';const bx=box(x,y,w,h,cs,leaf);
  let all=bx.svg+inner;if(!all)return'';
  let clip=null;if(bx.poly&&inner){clip=clipDef(`<polygon points="${pts(bx.poly)}"/>`);}
  return wrapG(all,{name:nameOf(el),m:ownM(el,r),clip,op:parseFloat(cs.opacity)});}
const html=getComputedStyle(document.documentElement),body=getComputedStyle(document.body);
const bgc=col(body.backgroundColor)&&col(body.backgroundColor).a>0?col(body.backgroundColor):col(html.backgroundColor);
const root=`<rect id="page-background" x="0" y="0" width="${W}" height="${H}" ${fa(bgc)}/>`+[...document.body.children].filter(n=>!SKIP.has(n.tagName)).map((n,i)=>({n,...zinfo(getComputedStyle(n),n,i)})).sort((p,q)=>p.lvl-q.lvl||p.z-q.z||p.i-q.i).map(k=>emitEl(k.n)).join('');
return{svg:root,defs:defs.join(''),imgs};}
'''

def build_svg(page, kind, names, fonts_css):
    vw, vh = SIZES[kind]
    page.set_viewport_size({'width': vw, 'height': vh})
    page.add_style_tag(content=css_pin(vh)); page.evaluate('document.fonts.ready'); page.wait_for_timeout(400)
    H = page.evaluate('Math.ceil(Math.max(document.documentElement.scrollHeight,document.body.scrollHeight))')
    page.evaluate("""H=>{const c=document.querySelector('.cookie');
      if(c){const h=c.offsetHeight;c.style.cssText+=';position:absolute!important;top:'+(H-h-10)+'px!important;bottom:auto!important'}}""", H)
    res = page.evaluate(f"({JS})", {'W': vw, 'H': H, 'names': names, 'menu': MENU, 'hatty': HATTY})
    body = res['svg']
    for i, src in enumerate(res['imgs']): body = body.replace(f'@@I{i}@@', src)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{vw}" height="{H}" viewBox="0 0 {vw} {H}">'
           f'<defs><style>{fonts_css}</style>{res["defs"]}</defs><g id="page">{body}</g></svg>')
    return svg, vw, H

def main(out, specs):
    os.makedirs(out, exist_ok=True)
    names = asset_names()
    def b64(f): return base64.b64encode(open(os.path.join(A, 'fonts', f), 'rb').read()).decode()
    fonts_css = (f"@font-face{{font-family:'{MENU}';src:url(data:font/ttf;base64,{b64('Persona5MenuFontPrototype-Regular.ttf')})}}"
                 f"@font-face{{font-family:'{HATTY}';src:url(data:font/ttf;base64,{b64('p5hatty-1.ttf')})}}")
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        for spec in specs:
            path, kind = spec.rsplit(':', 1); name = os.path.splitext(os.path.basename(path))[0]
            ctx = b.new_context(viewport={'width': SIZES[kind][0], 'height': SIZES[kind][1]})
            pg = ctx.new_page(); pg.goto('file://' + os.path.abspath(path)); pg.emulate_media(media='screen')
            svg, w, h = build_svg(pg, kind, names, fonts_css)
            open(f'{out}/{name}.svg', 'w').write(svg); print(name, f'{w}x{h}', f'{len(svg)/1e6:.2f} MB', 'layers:', svg.count(' id='))
            ctx.close()
        b.close()

if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
