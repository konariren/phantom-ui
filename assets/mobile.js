/* Mobile slide-out menu. Needs <button class="m-burger" data-open="icon-burger-open src"> in .m-top, and ransom.js loaded first. */
(function(){
  const L=[['Catalog','red'],['Clothes',''],['Accessories',''],['Tech',''],['The Crew',''],['Sign in','']];
  document.addEventListener('DOMContentLoaded',()=>{
    const b=document.querySelector('.m-burger'); if(!b) return;
    const d=document.createElement('nav'); d.className='drawer'; d.hidden=true; d.setAttribute('aria-label','Menu');
    d.innerHTML='<button class="close" aria-label="Close menu"><img src="'+b.dataset.open+'" alt=""></button>'+
      L.map(l=>'<a href="#"><span data-ransom'+(l[1]?'="'+l[1]+'"':'')+'>'+l[0]+'</span></a>').join('');
    document.querySelector('.phone').appendChild(d); ransomizeAll(d);
    const set=o=>{d.hidden=!o;document.body.style.overflow=o?'hidden':''};
    b.onclick=()=>set(true); d.querySelector('.close').onclick=()=>set(false);
    d.querySelectorAll('a').forEach(a=>a.onclick=e=>{e.preventDefault();set(false)});
    document.addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
  });
})();
