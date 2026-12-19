from build import build
IM=lambda p:'{{IMG:'+p+'}}'

# 1 LANDING
build('m-landing.html','Join the Phantom Thieves','''
.land{position:relative;height:calc(100svh - 60px);min-height:700px;overflow:hidden}
.land .red{position:absolute;inset:0;background:var(--red);clip-path:polygon(0 47%,100% 33%,100% 100%,0 100%)}
.land .edge{position:absolute;inset:0;background:#fff;clip-path:polygon(0 45.2%,100% 31.2%,100% 34.2%,0 48.2%)}
.land h1{position:absolute;z-index:3;top:22px;left:6%;right:6%;margin:0;text-align:center;font-size:clamp(30px,10.5vw,48px)}
.land h2{position:absolute;z-index:2;top:41%;left:4%;width:56%;margin:0;rotate:-9deg;font-size:clamp(24px,8vw,38px)}
.land .pose{position:absolute;z-index:3;right:-14%;bottom:0;width:84%}
.land .star{position:absolute;z-index:2;left:-18%;bottom:-8%;width:64%;rotate:10deg}
.land .go{position:absolute;z-index:6;left:6%;bottom:calc(120px + env(safe-area-inset-bottom,0px))}
''','''{{TOP:none}}
<main class="land">
 <div class="red"></div><div class="edge"></div>
 <img class="star" src="'''+IM('ui/star-cosmetic.png')+'''" alt="">
 <h1 data-ransom>Join the phantom thieves now</h1>
 <h2 data-ransom>Show world yourself</h2>
 <img class="pose" src="'''+IM('poses/pose-02.png')+'''" alt="">
 <span class="btn-wrap go"><a class="btn" href="#"><span data-ransom>Start here</span></a></span>
</main>{{COOKIE}}''','')

# 2 SIGN IN
build('m-signin.html','Sing In','''
.conf{height:236px}
.si{position:relative}
.si .pose{position:absolute;z-index:1;right:-6%;top:-34px;width:106%;pointer-events:none}
.pw{position:relative;z-index:2;margin-top:-36px}
.pw::before{content:"";position:absolute;inset:0;background:#fff;clip-path:polygon(0 26px,100% 0,100% 100%,0 100%)}
.panel{position:relative;background:#111;clip-path:polygon(0 36px,100% 10px,100% 100%,0 100%);padding:84px 24px calc(150px + env(safe-area-inset-bottom,0px))}
.panel h1{margin:0 0 .5em;rotate:-3deg;text-align:center}
.panel .label{font-size:1.2rem;margin:1rem 0 .3rem}.panel .r{text-align:right}
.or{text-align:center;margin:1.2rem 0 .8rem;font-size:1.1rem}
.gbtn{display:flex;align-items:center;justify-content:center;gap:.6rem;width:100%;font-size:1rem}
.g{display:inline-grid;place-items:center;width:1.6em;height:1.6em;border-radius:50%;background:#fff;color:#4285F4;font-size:.9em}
.panel .wide{margin:1.6rem 0 1rem}.panel .su{display:block;width:max-content;margin:0 auto}
.err{min-height:1.4em;text-align:center;margin:.6rem 0 0;color:var(--yellow)}
''','''{{TOP:chip}}
<main class="si">
 <div class="conf confetti"></div>
 <img class="pose" src="'''+IM('poses/pose-11.png')+'''" alt="">
 <div class="pw"><form class="panel" id="f" novalidate>
  <h1 data-ransom>Sing in</h1>
  <label class="label" for="u">Username/Email</label><input class="field" id="u" autocomplete="username">
  <label class="label r" for="p">Password</label><input class="field" id="p" type="password" autocomplete="current-password" style="clip-path:polygon(0 0,100% 10%,95% 100%,3% 92%)">
  <p class="or">OR</p>
  <span class="btn-wrap wide"><button type="button" class="btn btn-small gbtn"><span class="g">G</span> Sign up with Google</button></span>
  <span class="btn-wrap wide"><button class="btn" type="submit"><span data-ransom>Sing in</span></button></span>
  <span class="btn-wrap su"><button type="button" class="btn btn-small">Sign Up</button></span>
  <p class="err" id="e" aria-live="polite"></p>
 </form></div>
</main>{{COOKIE}}''','''
document.getElementById('f').onsubmit=e=>{e.preventDefault();
 document.getElementById('e').textContent=(u.value.trim()&&p.value)?'Sign in is not connected yet.':'Enter your username and password.'};''')

# 3 HOME
build('m-home.html','Phantom Thieves - Home','''
.band{position:relative;background:var(--red);padding:58px 34px 92px;clip-path:polygon(0 0,100% 18px,100% calc(100% - 24px),0 100%)}
.band .star{position:absolute;z-index:0}.band .s1{left:-26%;top:-14px;width:58%;rotate:8deg}.band .s2{right:-28%;bottom:-30px;width:62%;rotate:-12deg}
.sc{position:relative;z-index:2}
.sc .back{position:absolute;inset:40px -22px 30px;background:#000;border:3px solid #fff;border-radius:30px}
.sc .main{position:relative;height:300px;background:#000;border:3px solid #fff;border-radius:34px}
.sc h2{position:absolute;z-index:6;left:-10px;right:-10px;top:-24px;margin:0;text-align:center;white-space:nowrap}
.m .sc [data-ransom]{font-size:clamp(20px,6.8vw,28px)}
.sc img{position:absolute;top:50%;width:auto}
.sc .t1{left:-8%;height:152px;transform:translateY(-42%) rotate(-3deg)}
.sc .t2{right:-8%;height:152px;transform:translateY(-42%) rotate(3deg)}
.sc .h{left:50%;height:236px;transform:translate(-50%,-47%);z-index:3}
.news{padding:12px 18px 0;text-align:center}
.news h2{margin:.2em 0 .6em}
.news .ban{width:100%;border-radius:28px;display:block}
.news p{font-size:1.15rem;margin:1rem 0 1.6rem}
''','''{{TOP:none}}
<section class="band">
 <img class="star s1" src="'''+IM('ui/star-cosmetic.png')+'''" alt=""><img class="star s2" src="'''+IM('ui/star-cosmetic.png')+'''" alt="">
 <div class="sc"><div class="back"></div><div class="main"></div>
  <h2 data-ransom>New collection!</h2>
  <img class="t1" src="'''+IM('products/tee-graphic.png')+'''" alt=""><img class="t2" src="'''+IM('products/tee-skull.png')+'''" alt="">
  <img class="h" src="'''+IM('products/hoodie-phantom.png')+'''" alt="Phantom Thieve Hoodie">
 </div>
</section>
<section class="news pad-b">
 <h2 data-ransom>What's new?</h2>
 <img class="ban" src="'''+IM('products/banner-joker.jpg').replace('.jpg','.jpg')+'''" alt="">
 <p>Fresh drops. Nobody saw us take them.</p>
 <span class="btn-wrap"><a class="btn" href="#"><span data-ransom>Shop the drop</span></a></span>
</section>{{COOKIE}}''','')

# 4 CATALOG
build('m-catalog.html','Catalog','''
.cathead{position:relative;z-index:2;padding:22px 18px 60px}
.cathead h1{margin:0;rotate:-4deg;font-size:clamp(44px,15vw,72px)}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:22px 0 8px;scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;background:none;border:0;padding:10px 12px;cursor:pointer;color:#fff}.tab:nth-child(odd){rotate:-3deg}.tab:nth-child(even){rotate:2deg}
.tab [data-ransom]{font-size:clamp(22px,7vw,30px)}
.redsec{position:relative;z-index:1;background:var(--red);margin-top:-36px;padding:84px 0 70px;clip-path:polygon(0 30px,100% 0,100% calc(100% - 26px),0 100%)}
.redsec h2{text-align:center;margin:0 0 1em}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px 14px;padding:0 14px}
.card{background:#fff;color:#000;border-radius:24px;padding:12px 8px 14px;text-align:center;font-size:1.05rem;line-height:1.25}
.card:nth-child(even){margin-top:26px}
.ph{position:relative;aspect-ratio:1;margin-bottom:6px}.ph img{width:100%;height:100%;object-fit:contain;display:block}
.ph .mk{position:absolute;left:50%;top:40%;width:28%;height:auto;transform:translateX(-50%)}
.card b{display:block;font-weight:400;font-size:1.25rem;margin-top:4px}
.empty{grid-column:1/-1;background:#000;border:3px solid #fff;border-radius:28px;padding:1.6rem;text-align:center;font-size:1.15rem}
.tag{text-align:center;margin:2rem 14px 0}.tag [data-ransom]{font-size:clamp(20px,6.4vw,28px)}
.oth{position:relative;background:#fff;color:#000;margin-top:-28px;padding:78px 18px;text-align:center;clip-path:polygon(0 28px,100% 0,100% 100%,0 100%)}
.oth h2{margin:0 0 .5em}.oth p{font-size:1.1rem;margin:0}
''','''{{TOP:profile}}
<header class="cathead"><h1 data-ransom="red">Catalog</h1><div class="tabs" id="tabs" role="tablist"></div></header>
<section class="redsec">
 <h2 data-ransom>New collection!</h2>
 <div class="cards" id="cards"></div>
 <p class="tag" data-ransom>Don't let anyone tell you how to dress but please buy our clothes</p>
</section>
<section class="oth pad-b"><h2 data-ransom>Our other stuff</h2><p>Tech and accessories land soon.</p></section>{{COOKIE}}''','''
const IMG={tee:'{{IMG:products/tee-graphic.png}}',hoodie:'{{IMG:products/hoodie-phantom.png}}',skull:'{{IMG:products/tee-skull.png}}',mk:'{{IMG:ui/logo-mask.png}}'};
const P={clothes:[['Random Graphic Tee',5,'tee'],['Phantom Thieve Hoodie',30,'hoodie'],['Random Graphic Tee',5,'skull']],accessories:[],tech:[]};
const T=['accessories','clothes','tech'];let cur='clothes';
function draw(){
 const tb=document.getElementById('tabs');tb.innerHTML='';
 T.forEach(k=>{const b=document.createElement('button');b.className='tab';b.setAttribute('role','tab');b.setAttribute('aria-selected',k===cur);
  b.innerHTML='<span data-ransom'+(k===cur?'="redhalo"':'')+'>'+k[0].toUpperCase()+k.slice(1)+'</span>';b.onclick=()=>{cur=k;draw()};tb.appendChild(b)});
 ransomizeAll(tb);
 const c=document.getElementById('cards');c.innerHTML='';
 if(!P[cur].length)c.innerHTML='<div class="empty">Nothing here yet. Check back soon.</div>';
 P[cur].forEach(p=>{const d=document.createElement('article');d.className='card';
  d.innerHTML='<div class="ph"><img src="'+IMG[p[2]]+'" alt="">'+''+'</div><span></span><b>'+p[1]+'$</b>';
  d.querySelector('span').textContent=p[0];c.appendChild(d)});
}
draw();''')

# 5 CREW
build('m-crew.html','Meet the Crew','''
.ch{position:relative;height:440px;overflow:hidden}
.ch .red{position:absolute;inset:0;background:var(--red);clip-path:polygon(0 52%,100% 34%,100% 100%,0 100%)}
.ch .edge{position:absolute;inset:0;background:#fff;clip-path:polygon(0 50.2%,100% 32.2%,100% 35.2%,0 53.2%)}
.ch h1{position:absolute;z-index:3;top:20px;left:6%;width:80%;margin:0;rotate:-4deg;font-size:clamp(34px,12vw,54px)}
.ch .sub{position:absolute;z-index:3;left:6%;top:150px;width:52%;margin:0;font-size:1.1rem}
.ch .pose{position:absolute;z-index:2;right:-10%;bottom:0;width:70%}
.ch .star{position:absolute;z-index:1;left:-20%;bottom:-12%;width:58%;rotate:12deg}
.ft{position:relative;z-index:3;margin:-26px 16px 0}
.ft .back{position:absolute;inset:12px -8px -10px;background:#000;border:3px solid #fff;border-radius:34px;transform:rotate(1.6deg)}
.ft .main{position:relative;background:#000;border:3px solid #fff;border-radius:34px;padding:1.4rem 1.2rem 1.4rem;text-align:center}
.ft img{width:104%;margin:-3.6rem 0 .4rem -2%;display:block}
.ft h2{margin:0 0 .3em}
.role{display:inline-block;background:#fff;color:#000;padding:.15em .8em;rotate:-2deg;margin-bottom:.8rem}
.ft p{margin:0 0 1.2rem;font-size:1.1rem}
.hint{margin:2.2rem 16px .2rem;font-size:1.05rem}
.car{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:18px 16px 24px;scrollbar-width:none}.car::-webkit-scrollbar{display:none}
.pc{flex:0 0 72%;scroll-snap-align:center;padding:0;border:3px solid #fff;border-radius:26px;background:#000;cursor:pointer;transition:transform .15s}
.pc img{width:100%;display:block;border-radius:22px}.pc:nth-child(odd){rotate:-1.5deg}.pc:nth-child(even){rotate:1.2deg;margin-top:14px}
.pc[aria-pressed=true]{border-color:var(--yellow);transform:translateY(-6px)}
''','''{{TOP:profile}}
<section class="ch"><div class="red"></div><div class="edge"></div>
 <img class="star" src="'''+IM('ui/star-cosmetic.png')+'''" alt="">
 <h1 data-ransom>Meet the crew</h1><p class="sub">Nine thieves. One mission. Pick your favorite.</p>
 <img class="pose" src="'''+IM('poses/pose-06.png')+'''" alt=""></section>
<section class="ft" aria-live="polite"><div class="back"></div><div class="main">
 <img id="fi" src="" alt=""><h2 id="fn" data-ransom></h2><span class="role" id="fr"></span><p id="fq"></p>
 <span class="btn-wrap"><a class="btn" href="#"><span data-ransom>Recruit</span></a></span></div></section>
<p class="hint">Swipe to pick a thief</p>
<div class="car pad-b" id="car"></div>{{COOKIE}}''','''
const C=[['Joker','Leader','Wears the mask. Steals the show.','{{IMG:party/joker.png}}'],['Skull','Muscle','Loud on purpose, loyal on principle.','{{IMG:party/skull.png}}'],['Mona','Mascot','Not a cat. Allegedly.','{{IMG:party/mona.png}}'],['Panther','Face','Style is a weapon. She is armed.','{{IMG:party/panther.png}}'],['Fox','Artist','Everything is a canvas, including your plans.','{{IMG:party/fox.png}}'],['Queen','Strategist','Plans the heist, then the backup plan.','{{IMG:party/queen.png}}'],['Noir','Charmer','Polite until she isn\\u2019t.','{{IMG:party/noir.png}}'],['Navi','Navigator','Sees everything. Tells you most of it.','{{IMG:party/navi.png}}'],['Crow','Wildcard','Trust issues, premium edition.','{{IMG:party/crow.png}}']];
const car=document.getElementById('car');
function show(i){const c=C[i];fi.src=c[3];fi.alt=c[0];fn.textContent=c[0];ransomize(fn);fr.textContent=c[1];fq.textContent=c[2];
 car.querySelectorAll('.pc').forEach((b,k)=>b.setAttribute('aria-pressed',k===i))}
C.forEach((c,i)=>{const b=document.createElement('button');b.className='pc';b.setAttribute('aria-label',c[0]+', '+c[1]);b.innerHTML='<img src="'+c[3]+'" alt="">';b.onclick=()=>show(i);car.appendChild(b)});
show(0);''')

# 6 CART
build('m-cart.html','Your Loot - Cart','''
.hd{position:relative;padding:20px 18px 6px}
.hd h1{margin:0 0 .3em;rotate:-3deg;font-size:clamp(40px,14vw,66px)}.hd p{margin:0;font-size:1.1rem}
.star{position:absolute;right:-22%;top:40px;width:56%;rotate:-14deg;z-index:0}
.list{position:relative;z-index:2;padding:34px 14px 0}
.item{position:relative;display:grid;grid-template-columns:84px 1fr;gap:.2rem 1rem;align-items:center;background:#fff;color:#000;border-radius:26px;padding:12px 16px 12px 12px;margin:0 0 26px}
.item:nth-child(odd){rotate:-.8deg}.item:nth-child(even){rotate:.8deg;margin-left:12px}
.item img{width:84px;height:84px;object-fit:contain;margin-top:-26px;grid-row:span 2}
.item h3{margin:0;font-size:1.2rem;font-weight:400;line-height:1.2}.item .price{font-size:1.2rem}
.q{display:flex;align-items:center;gap:.5rem;grid-column:2}.q button{width:42px;height:42px;border:0;background:var(--ui-grey);color:#000;font:inherit;font-size:1.4rem;cursor:pointer;clip-path:polygon(8% 0,100% 8%,92% 100%,0 92%)}
.q output{min-width:1.6ch;text-align:center;font-size:1.3rem}.q .rm{width:auto;height:auto;background:none;clip-path:none;color:var(--red-dark);font-size:1rem;margin-left:auto;text-decoration:underline;text-underline-offset:4px}
.empty{background:#000;border:3px solid #fff;border-radius:34px;padding:1.8rem;text-align:center;font-size:1.15rem}
.rzw{position:relative;margin-top:18px}.rzw::before{content:"";position:absolute;inset:0;background:#fff;clip-path:polygon(0 38px,100% 0,100% 100%,0 100%)}
.rz{position:relative;background:var(--red);padding:160px 16px 56px;clip-path:polygon(0 48px,100% 10px,100% 100%,0 100%)}
.sw{position:relative}.sw .back{position:absolute;inset:14px -8px -10px;background:#000;border:3px solid #fff;border-radius:34px;transform:rotate(1.6deg)}
.sum{position:relative;background:#000;border:3px solid #fff;border-radius:34px;padding:1.6rem 1.2rem 1.2rem}
.sum .pose{position:absolute;z-index:5;right:3%;bottom:calc(100% - 34px);width:46%;pointer-events:none}
.row{display:flex;justify-content:space-between;font-size:1.15rem;margin:.5rem 0}.row .off{color:var(--yellow)}
.free{font-size:.95rem;margin:.4rem 0 1rem}
.promo{display:flex;gap:.6rem;align-items:center}.promo .field{height:52px;flex:1;min-width:0}
.msg{min-height:1.4em;margin:.4rem 0 0;font-size:.95rem}
.bar{position:sticky;bottom:0;z-index:30;display:flex;align-items:center;justify-content:space-between;gap:1rem;background:#fff;color:#000;margin-top:0;padding:12px 16px calc(12px + env(safe-area-inset-bottom,0px));clip-path:polygon(0 14px,100% 0,100% 100%,0 100%);padding-top:24px}
.bar small{display:block;font-size:.85rem}.bar b{font-weight:400;font-size:1.7rem}.bar .btn{background:#000;color:#fff;font-size:1.3rem;padding:.55em 1.6em}
''','''{{TOP:profile}}
<header class="hd"><img class="star" src="'''+IM('ui/star-cosmetic.png')+'''" alt=""><h1 data-ransom>Your loot</h1><p id="note"></p></header>
<section class="list" id="items"></section>
<div class="rzw"><section class="rz"><div class="sw"><div class="back"></div><div class="sum">
 <img class="pose" src="'''+IM('poses/pose-07.png')+'''" alt="">
 <div class="row"><span>Items</span><span id="sub"></span></div>
 <div class="row" id="disc" hidden><span>Code HEIST</span><span class="off" id="dv"></span></div>
 <div class="row"><span>Shipping</span><span id="ship"></span></div><p class="free" id="free"></p>
 <div class="promo"><input class="field" id="code" placeholder="Promo code" aria-label="Promo code" autocomplete="off"><span class="btn-wrap"><button class="btn btn-small" id="apply" type="button">Apply</button></span></div>
 <p class="msg" id="msg" aria-live="polite"></p></div></div></section></div>
<div class="bar"><div><small>Total</small><b id="tot">0$</b></div><span class="btn-wrap"><a class="btn" href="#" id="go"><span data-ransom>Steal it</span></a></span></div>''','''
const IMG={hoodie:'{{IMG:products/hoodie-phantom.png}}',tee:'{{IMG:products/tee-graphic.png}}',skull:'{{IMG:products/tee-skull.png}}'};
let items=[{id:'hoodie',name:'Phantom Thieve Hoodie',price:30,qty:1},{id:'tee',name:'Random Graphic Tee',price:5,qty:2},{id:'skull',name:'Random Graphic Tee',price:5,qty:1}],promo=false;
const $=id=>document.getElementById(id),fmt=n=>(Number.isInteger(n)?n:n.toFixed(2))+'$';
function render(){const box=$('items');box.innerHTML='';
 items.forEach((it,i)=>{const d=document.createElement('article');d.className='item';
  d.innerHTML='<img src="'+IMG[it.id]+'" alt=""><div><h3></h3><div class="price"></div></div><div class="q"><button type="button" aria-label="Fewer">-</button><output></output><button type="button" aria-label="More">+</button><button class="rm" type="button">drop it</button></div>';
  d.querySelector('h3').textContent=it.name;d.querySelector('.price').textContent=fmt(it.price*it.qty);d.querySelector('output').textContent=it.qty;
  const b=d.querySelectorAll('.q button');
  b[0].onclick=()=>{it.qty--;if(it.qty<1)items.splice(i,1);render()};b[1].onclick=()=>{it.qty=Math.min(9,it.qty+1);render()};b[2].onclick=()=>{items.splice(i,1);render()};
  box.appendChild(d)});
 if(!items.length)box.innerHTML='<div class="empty">Nothing here yet. Go steal something.</div>';
 const n=items.reduce((a,b)=>a+b.qty,0),sub=items.reduce((a,b)=>a+b.price*b.qty,0),dv=promo?Math.round(sub*.1*100)/100:0,base=sub-dv,ship=!items.length||base>=50?0:4;
 $('note').textContent=n?n+(n===1?' item':' items')+' ready to go.':'';$('sub').textContent=fmt(sub);$('disc').hidden=!promo;$('dv').textContent='-'+fmt(dv);
 $('ship').textContent=ship?fmt(ship):'Free';$('free').textContent=!items.length?'':base>=50?'Free shipping. Thieves, not monsters.':'Add '+fmt(50-base)+' more for free shipping.';
 $('tot').textContent=fmt(base+ship);$('go').style.opacity=items.length?1:.4}
$('apply').onclick=()=>{const v=$('code').value.trim().toUpperCase();
 if(v==='HEIST'){promo=true;$('msg').textContent='Code applied: 10% off.'}else{promo=false;$('msg').textContent=v?'That code does not work. Try again.':'Enter a code first.'}render()};
$('go').onclick=e=>{e.preventDefault();if(items.length)$('msg').textContent='Checkout is not connected yet.'};
render();''')
