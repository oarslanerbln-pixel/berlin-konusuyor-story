"""Batch 7: Salon – a quiet, premium evening layout (midnight ground, champagne hairlines, serif headline)."""
import datetime
from common import page, brand, tr_upper

GOLD, INK, CREAM = '#C9A96E', '#0B1020', '#F3ECDF'


# ───────────── SALON: framed editorial card, hairlines draw in, serif headline rises line by line ─────────────
def salon(it, meta):
    words = it['title'].split()
    hl = ' '.join(f'<span class="w"><span>{w}</span></span>' for w in words)
    dn = meta['date_num']
    if it['tag'].upper() == 'YARIN':  # the card is about tomorrow: show tomorrow's date
        dn = (datetime.datetime.strptime(dn, '%d.%m.%Y') + datetime.timedelta(days=1)).strftime('%d.%m.%Y')
    eyebrow = f'{tr_upper(it["tag"])}<em>·</em>{dn}'
    et = (f'<div id="et"><b>SANA ETKİSİ</b><p>{it["etki"]}</p></div>' if it.get('etki') else '')
    body = ('<canvas id="g" width="1080" height="1920" style="position:absolute;inset:0"></canvas>'
            '<div id="glow"></div>'
            '<svg id="fr" viewBox="0 0 1080 1920" width="1080" height="1920">'
            '<rect id="fr1" x="44" y="44" width="992" height="1832" fill="none"/>'
            '<path class="cn" d="M44 104V44h60M976 44h60v60M1036 1816v60h-60M104 1876H44v-60"/></svg>'
            + brand(color=CREAM, accent=GOLD, icon_top=CREAM) +
            f'<div id="cnt">{meta["idx"]:02d}<i>/</i>{meta["total"]:02d}</div>'
            f'<div id="c"><div id="eb">{eyebrow}</div>'
            f'<h1 id="h">{hl}</h1><div id="rule"><span></span><i></i><span></span></div>'
            f'<p id="b">{it["body"]}</p>{et}'
            f'<div id="src"><span>KAYNAK</span>{it["source"]}</div></div>')
    css = f"""#s{{background:radial-gradient(120% 80% at 50% 30%,#141B30 0%,{INK} 58%,#05070E 100%)}}
#glow{{position:absolute;width:1200px;height:1200px;left:-60px;top:-200px;border-radius:50%;
  background:radial-gradient(circle,rgba(201,169,110,.16),rgba(201,169,110,0) 62%);filter:blur(10px)}}
#fr{{position:absolute;inset:0;z-index:2}}
#fr1{{stroke:rgba(201,169,110,.28);stroke-width:1.5}}
.cn{{fill:none;stroke:{GOLD};stroke-width:3}}
#cnt{{position:absolute;right:150px;top:262px;font:400 34px PF;color:{CREAM};letter-spacing:2px;z-index:20}}
#cnt i{{font-style:normal;color:{GOLD};margin:0 8px}}
#c{{position:absolute;left:96px;right:96px;top:600px;z-index:5}}
#eb{{font:600 24px IN;letter-spacing:9px;color:{GOLD};display:flex;align-items:center;gap:20px}}
#eb em{{font-style:normal;opacity:.6}}
#eb:before{{content:'';width:56px;height:2px;background:{GOLD}}}
#h{{margin-top:38px;font:900 var(--hs,98px)/1.1 PF;color:{CREAM};letter-spacing:-.5px}}
.w{{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}}.w span{{display:inline-block}}
#rule{{display:flex;align-items:center;gap:16px;margin:46px 0 42px;width:260px}}
#rule span{{flex:1;height:2px;background:{GOLD};transform-origin:center}}
#rule i{{width:12px;height:12px;border:2px solid {GOLD};transform:rotate(45deg)}}
#b{{font:500 var(--bs,52px)/1.5 IN;color:#E2DACB}}
#et{{margin-top:48px;padding:30px 0 0;border-top:1.5px solid rgba(201,169,110,.55)}}
#et b{{display:block;font:600 22px IN;letter-spacing:8px;color:{GOLD};margin-bottom:14px}}
#et p{{font:400 var(--es,48px)/1.38 PF;color:{CREAM}}}
#src{{margin-top:52px;font:500 25px IN;letter-spacing:2px;color:rgba(243,236,223,.62);z-index:5}}
#src span{{color:{GOLD};letter-spacing:7px;font-weight:600;margin-right:18px}}"""
    js = r"""
const $=i=>document.getElementById(i);
// fine film grain, drawn once
(()=>{const g=$('g').getContext('2d'),im=g.createImageData(1080,1920),d=im.data;
  for(let k=0;k<d.length;k+=4){const v=rnd(k*.25)*255;d[k]=d[k+1]=d[k+2]=v;d[k+3]=10}g.putImageData(im,0,0)})();
const fr=$('fr1'),L=2*(992+1832);fr.style.strokeDasharray=L;
const cn=[...document.querySelectorAll('.cn')];cn.forEach(c=>{const l=c.getTotalLength();c.style.strokeDasharray=l;c.dataset.l=l});
const ws=[...document.querySelectorAll('.w span')],TH=1.0,TB=TH+ws.length*.08+.5;window.DUR=Math.max(7,TB+3.4);
const parts=['eb','b','et','src'].map($).filter(Boolean),rs=[...document.querySelectorAll('#rule span')],rd=document.querySelector('#rule i');
window.fit=()=>{const S0=$('s'),c=$('c');let hs=98,bs=52,es=48,top=600;
  const set=()=>{S0.style.setProperty('--hs',hs+'px');S0.style.setProperty('--bs',bs+'px');S0.style.setProperty('--es',es+'px');c.style.top=top+'px'};
  const low=()=>c.offsetTop+c.offsetHeight;
  for(let k=0;k<30&&low()>1660;k++){if(top>500){top-=20}else{hs=Math.max(70,hs-3);bs=Math.max(42,bs-1.2);es=Math.max(38,es-1.2)}set()}
  // centre the block optically when there is spare room
  const spare=1660-low();if(spare>120){top+=Math.min(110,spare/2);set()}};
window.SFX=[{t:.2,k:'amb',v:.25,d:8},{t:TH+.1,k:'tick',v:.35},{t:TB,k:'tick',v:.3}];
window.render=t=>{
  fr.style.strokeDashoffset=L*(1-eio(seg(t,0,1.6)));
  cn.forEach(c=>c.style.strokeDashoffset=c.dataset.l*(1-eo(seg(t,.4,1.2))));
  $('glow').style.transform=`translate(${Math.sin(t*.22)*90}px,${Math.cos(t*.17)*70+seg(t,0,2)*60}px)`;
  const pe=eo(seg(t,.6,1.3));$('eb').style.opacity=pe;$('eb').style.transform=`translateX(${(1-pe)*-30}px)`;
  ws.forEach((w,i)=>{const p=eo(seg(t,TH+i*.08,TH+i*.08+.7));w.style.transform=`translateY(${(1-p)*115}%)`});
  const pr=eio(seg(t,TB-.4,TB+.4));rs.forEach(r=>r.style.transform=`scaleX(${pr})`);rd.style.opacity=pr;
  [['b',TB],['et',TB+.45],['src',TB+.9]].forEach(([id,t0])=>{const e=$(id);if(!e)return;const p=eo(seg(t,t0,t0+.8));
    e.style.opacity=p;e.style.transform=`translateY(${(1-p)*26}px)`})};
"""
    return page(body, css, js)


STYLES7 = dict(salon=salon)
