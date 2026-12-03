/* Sheket – מונה מבקרים אנונימי (בלי עוגיות, בלי IP). ראו /privacy.html סעיף 4 */
(function(){try{
var U='https://script.google.com/macros/s/AKfycbzSYu7GL3TpwhKWfQ3fN73CTlsiyylxvnD0MqLCtiwBn3j7M-meUfrj-1zCkohyemjY/exec';
if(location.hostname!=='sheket-9a9a.web.app'||navigator.webdriver||window.__skStats)return;window.__skStats=1;
function rid(){return Date.now().toString(36)+Math.random().toString(36).slice(2,10)}
var L={},S={};try{L=localStorage;S=sessionStorage}catch(e){}
function g(o,k){try{return o.getItem(k)}catch(e){return null}}function p(o,k,v){try{o.setItem(k,v)}catch(e){}}
var v=g(L,'sk-v'),n='0';if(!v){v=rid();p(L,'sk-v',v);n='1'}
var now=Date.now(),s=g(S,'sk-s'),last=+g(S,'sk-l')||0,isNew=false;
if(!s||now-last>30*60*1000){s=rid();isNew=true;p(S,'sk-s',s);p(S,'sk-u','0')}
p(S,'sk-l',String(now));
function src(){var q=new URLSearchParams(location.search),u=q.get('utm_source')||q.get('src');if(u)return u.toLowerCase();
 var r=document.referrer;if(!r)return 'ישיר';try{var h=new URL(r).hostname.replace(/^www\./,'');if(h===location.hostname)return 'פנימי';
 var m={'instagram':'instagram','tiktok':'tiktok','google':'google','facebook':'facebook','whatsapp':'whatsapp','bing':'bing','t.co':'x','youtube':'youtube','chatgpt':'chatgpt','perplexity':'perplexity'};
 for(var k in m)if(h.indexOf(k)>-1)return m[k];return h}catch(e){return 'אחר'}}
var dev=(window.matchMedia&&matchMedia('(pointer:coarse)').matches)?'נייד':'מחשב';
function send(d){d.k='a';d.v=v;d.s=s;var b=new URLSearchParams(d);try{if(navigator.sendBeacon&&navigator.sendBeacon(U,b))return}catch(e){}
 try{fetch(U,{method:'POST',body:b,mode:'no-cors',keepalive:true})}catch(e){}}
if(isNew)send({t:'s',n:n,p:location.pathname,r:src(),d:dev});
var acc=+g(S,'sk-u')||0,since=document.visibilityState==='visible'?Date.now():0,sent=-1;
function tot(){return acc+(since?Math.round((Date.now()-since)/1000):0)}
function flush(){var u=tot();if(u!==sent&&u>0){sent=u;send({t:'e',u:String(u)})}}
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden'){acc=tot();since=0;p(S,'sk-u',String(acc));p(S,'sk-l',String(Date.now()));flush()}else{since=Date.now();p(S,'sk-l',String(Date.now()))}});
setInterval(function(){if(document.visibilityState==='visible')flush()},60000);
addEventListener('pagehide',function(){acc=tot();since=document.visibilityState==='visible'?Date.now():0;p(S,'sk-u',String(acc));p(S,'sk-l',String(Date.now()));flush()});
}catch(e){}})();
