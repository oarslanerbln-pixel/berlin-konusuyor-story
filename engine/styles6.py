"""Batch 6: full-bleed newspaper variants of prisma_gazete — bigger type, 'Sana etkisi' kutusu.

gazete     : tam sayfa gazete, iki sütun, serif gövde, drop cap
gazete_tek : tam sayfa, tek sütun, sans gövde — en okunaklısı
prisma_xl  : ekranı kaplayan split-flap çevirme + tam sayfa gazete
"""
from common import page, brand, tv, tr_upper, RED

PAPER = r"""{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),im=g.createImageData(256,256);
 for(let i=0;i<im.data.length;i+=4){const v=200+rnd(i*.37)*55;im.data[i]=v;im.data[i+1]=v-6;im.data[i+2]=v-18;im.data[i+3]=60}
 g.putImageData(im,0,0);const u=c.toDataURL();document.querySelectorAll('.pg,.fa').forEach(e=>e.style.backgroundImage=`url(${u})`)}"""


def _count(meta, color, top=268):
    return (f'<div id="cnt" style="position:absolute;right:80px;top:{top}px;font:600 24px IN;letter-spacing:4px;'
            f'color:{color};z-index:20">{meta["idx"]} / {meta["total"]}</div>')


def _index(it, meta):
    tl = meta.get('titles', [it['title']])
    if len(tl) < 2:
        return ''
    return ('<div class="ix"><b>BUGÜNKÜ SAYIDA</b>' + ''.join(
        f'<div class="{"on" if j + 1 == meta["idx"] else ""}"><em>{j + 1}</em>'
        f'{(x[:40] + "…") if len(x) > 41 else x}</div>' for j, x in enumerate(tl)) + '</div>')


def _sheet(it, meta, words=True, cls='', stamp=True, index=True):
    """The newspaper page itself (full-bleed)."""
    st = it.get('stamp', 'EXTRA' if meta['idx'] == 1 else '') if stamp else ''
    h1 = (' '.join(f'<span class="w"><span>{w}</span></span>' for w in it['title'].split())
          if words else it['title'])
    et = (f'<div class="et"><b>SANA ETKİSİ</b><span>{it["etki"]}</span></div>' if it.get('etki') else '')
    cls = (cls + ('' if index else ' noix')).strip()
    return (f'<div class="pg {cls}"><div class="mh">Berlin Gündemi</div>'
            f'<div class="dl"><span>SAYI {meta["idx"]:03d}</span><span>{meta["date_long"]}</span>'
            f'<span>BERLİN BASKISI</span></div>'
            f'<div class="kk">{tr_upper(it["tag"])}</div><h1>{h1}</h1>'
            f'<div class="cols"><p>{it["body"]}</p></div>{et}'
            + (_index(it, meta) if index else '') +
            f'<div class="ft"><span>KAYNAK: {it["source"]}</span><span>@berlin.konusuyor</span></div>'
            + (f'<div class="st">{st}</div>' if st else '') + '</div>')


def _sheet_css(hs, bs, cols, serif_body=True, pad_top=334):
    bodyfont = f'400 var(--bs,{bs}px)/1.46 PF' if serif_body else f'500 var(--bs,{bs}px)/1.5 IN'
    drop = (f""".cols p::first-letter{{float:left;font:900 var(--dc,{int(bs*3.1)}px)/.84 PF;margin:8px 16px 0 0;color:{RED}}}"""
            if serif_body else '')
    return f""".pg{{position:absolute;inset:0;background-color:#EEE7D6;padding:{pad_top}px 70px 70px;overflow:hidden}}
.mh{{font:700 102px/1 FK;text-align:center;color:#111;padding-bottom:20px}}
.dl{{display:flex;justify-content:space-between;border-top:5px double #111;border-bottom:5px double #111;padding:12px 4px;
  font:400 23px PF;letter-spacing:3px;color:#222;text-transform:uppercase}}
.kk{{margin:40px 0 12px;font:900 31px PF;letter-spacing:7px;color:{RED}}}
.pg h1{{font:900 var(--hs,{hs}px)/1.02 PF;color:#111;letter-spacing:-2px}}
.w{{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:8px}}.w span{{display:inline-block}}
.cols{{column-count:{cols};column-gap:44px;{'column-rule:1px solid #9a9080;' if cols > 1 else ''}
  margin-top:38px;border-top:2px solid #111;padding-top:30px}}
.cols p{{font:{bodyfont};color:#1c1c1c}}
{drop}
.et{{margin-top:40px;border:4px double #111;padding:26px 30px;background:rgba(255,255,255,.55)}}
.et b{{display:block;font:900 23px PF;letter-spacing:6px;color:{RED};margin-bottom:12px}}
.et span{{font:600 var(--es,38px)/1.42 IN;color:#111}}
.noix .et{{position:absolute;left:70px;right:70px;bottom:140px;margin:0}}
.ix{{position:absolute;left:70px;right:70px;bottom:128px;border-top:2px solid #111;padding-top:18px;font:400 27px/1.55 PF;color:#5a5244}}
.ix b{{display:block;font:900 21px PF;letter-spacing:5px;color:#111;margin-bottom:8px}}
.ix em{{font:900 27px PF;font-style:normal;color:{RED};display:inline-block;width:38px}}
.ix .on{{color:#111;font-weight:900}}
.ft{{position:absolute;left:70px;right:70px;bottom:62px;display:flex;justify-content:space-between;border-top:1px solid #111;
  padding-top:14px;font:400 22px PF;letter-spacing:3px;color:#444}}
.st{{position:absolute;right:70px;top:112px;font:800 76px PO;letter-spacing:10px;color:{RED};border:8px solid {RED};
  padding:2px 22px 0;outline:3px solid {RED};outline-offset:6px;mix-blend-mode:multiply;opacity:0;z-index:5;
  -webkit-mask-image:radial-gradient(circle at 30% 40%,#000 55%,rgba(0,0,0,.55) 75%,#000 90%)}}"""


FIT_JS = r"""window.fit=()=>{const S=document.getElementById('s'),pg=document.querySelector('.pg'),
 cols=pg.querySelector('.cols'),et=pg.querySelector('.et'),nx=pg.classList.contains('noix');
 const stop=pg.querySelector('.ix')||((nx&&et)?et:pg.querySelector('.ft'));
 const last=()=>(nx?cols:(et||cols)).getBoundingClientRect().bottom;
 let hs=HS,bs=BS,es=38;
 for(let k=0;k<26&&last()>stop.getBoundingClientRect().top-30;k++){
   hs=Math.max(66,hs-5);bs=Math.max(28,bs-1.2);es=Math.max(28,es-1);
   S.style.setProperty('--hs',hs+'px');S.style.setProperty('--bs',bs+'px');
   S.style.setProperty('--dc',Math.round(bs*3.1)+'px');S.style.setProperty('--es',es+'px')}};"""


SHEET_JS = r"""
const $=i=>document.getElementById(i),ws=[...document.querySelectorAll('.w span')],ST=document.querySelector('.st');
const q=s=>document.querySelector(s);
PAPER_HOOK
const TH=1.15,TB=TH+ws.length*.075+.6,TS=TB+1.0;window.DUR=Math.max(10,TS+3.2);
window.SFX=[{t:.05,k:'amb',d:window.DUR},...ws.map((w,i)=>({t:TH+i*.075+.04,k:'tick',v:.3})),
  {t:TB+.5,k:'click',v:.45},...(ST?[{t:TS,k:'thud'}]:[])];
const fade=(el,t0,t,dy=24)=>{if(!el)return;const p=eo(seg(t,t0,t0+.7));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*dy}px)`};
window.render=t=>{
  fade(q('.mh'),.1,t,16);
  const d=eo(seg(t,.5,1.25));const dl=q('.dl');dl.style.opacity=d;dl.style.transform=`scaleX(${.25+.75*d})`;dl.style.transformOrigin='0 50%';
  fade(q('.kk'),.85,t,12);
  ws.forEach((w,i)=>{const p=eo(seg(t,TH+i*.075,TH+i*.075+.6));w.style.transform=`translateY(${(1-p)*105}%)`});
  fade(q('.cols'),TB,t,26);fade(q('.et'),TB+.45,t,30);fade(q('.ix'),TB+.7,t,16);fade(q('.ft'),TB+.85,t,10);
  if(ST){const p=seg(t,TS,TS+.16);ST.style.opacity=p*.92;ST.style.transform=`rotate(-13deg) scale(${2.4-1.4*eo(p)})`}
  let sh=0;if(ST&&t>TS+.1&&t<TS+.3)sh=(rnd(Math.floor(t*60))-.5)*13*(1-seg(t,TS+.1,TS+.3));
  q('.pg').style.transform=`translate(${sh}px,${sh*.6}px)`};
"""


def _full(it, meta, cols, serif_body, hs, bs):
    body = brand(color='#111', accent=RED, icon_top='#111') + _count(meta, '#6b6354') + _sheet(it, meta)
    css = _sheet_css(hs, bs, cols, serif_body)
    js = (f'const HS={hs},BS={bs};' + FIT_JS
          + SHEET_JS.replace('PAPER_HOOK', PAPER))
    return page(body, css, js)


def gazete(it, meta):
    """Tam sayfa gazete · iki sütun · serif gövde · drop cap."""
    return _full(it, meta, 2, True, 124, 40)


def gazete_tek(it, meta):
    """Tam sayfa gazete · tek sütun · sans gövde — en okunaklı."""
    return _full(it, meta, 1, False, 132, 46)


def prisma_xl(it, meta):
    """Ekranı kaplayan split-flap çevirme, ardından tam sayfa gazete."""
    N, W, H, R = 24, 45, 1920, 12.99
    stamp = it.get('stamp', 'EXTRA' if meta['idx'] == 1 else '')
    face_a = (f'<div class="fa">{tv(420)}<div class="w1">BERLİN</div><div class="w2">KONUŞUYOR</div>'
              '<div class="w3">HER SABAH 08:30 · GÜNDEM</div></div>')
    face_b = _sheet(it, meta, words=False, cls='flat', stamp=False, index=False)
    faces = [face_a, face_b, '<div class="fc0"></div>']
    slats = ''.join(
        f'<div class="sl" style="left:{i*W}px">' +
        ''.join(f'<div class="fc" style="transform:rotateY({k*120}deg) translateZ({R}px)">'
                f'<div class="cnt2" style="left:{-i*W}px">{f}</div><div class="sh"></div></div>'
                for k, f in enumerate(faces)) + '</div>' for i in range(N))
    body = (brand(color='#111', accent=RED, icon_top='#111') + _count(meta, '#6b6354') +
            f'<div id="in">{slats}</div><div id="gl"></div><div id="cone"></div>'
            + (f'<div class="st" id="stamp">{stamp}</div>' if stamp else ''))
    css = _sheet_css(124, 52, 2) + f"""
.st{{z-index:9}}
#s{{background:#0c0c0f}}
#in{{position:absolute;inset:0;width:{N*W}px;height:{H}px;perspective:3000px;background:#050505;overflow:hidden}}
.sl{{position:absolute;top:0;width:{W}px;height:{H}px;transform-style:preserve-3d}}
.fc{{position:absolute;inset:0;overflow:hidden;backface-visibility:hidden;box-shadow:inset -1px 0 0 rgba(0,0,0,.20)}}
.cnt2{{position:absolute;top:0;width:{N*W}px;height:{H}px}}
.sh{{position:absolute;inset:0;background:#000;opacity:0}}
.fa{{position:absolute;inset:0;background:{RED};display:flex;flex-direction:column;align-items:center;padding-top:300px}}
.w1{{font:800 136px/1 PO;color:#fff;margin-top:80px;letter-spacing:2px}}
.w2{{font:800 108px/1.05 PO;color:#111}}
.w3{{position:absolute;bottom:200px;font:600 30px IN;letter-spacing:8px;color:#fff}}
.fc0{{position:absolute;inset:0;background:#111}}
.brand,#cnt{{opacity:0}}
#gl{{position:absolute;inset:0;pointer-events:none;z-index:8;
  background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.26) 50%,transparent 58%) no-repeat;
  background-size:300% 100%;mix-blend-mode:screen}}
#cone{{position:absolute;inset:0;pointer-events:none;z-index:7;mix-blend-mode:soft-light;
  background:radial-gradient(62% 36% at 30% 0%,rgba(255,240,210,.5),transparent 70%),
  radial-gradient(62% 36% at 70% 0%,rgba(255,240,210,.5),transparent 70%),linear-gradient(transparent 64%,rgba(0,0,0,.30))}}"""
    js = r"""
const $=i=>document.getElementById(i),sls=[...document.querySelectorAll('.sl')],r=RR;
const q=s=>document.querySelector(s),ST=$('stamp');
PAPER_HOOK
const HS=124,BS=52;
FIT_HOOK
const T0=1.1,STEP=.052,ROT=.8,TS=T0+(sls.length-1)*STEP+ROT+.4;window.DUR=Math.max(12,TS+4.4);
window.SFX=[{t:0,k:'amb',d:window.DUR},{t:T0,k:'whirr',d:(sls.length-1)*STEP+ROT},
  ...sls.map((_,i)=>({t:T0+i*STEP+ROT*.72,k:'click',v:.55+rnd(i)*.4})),...(ST?[{t:TS,k:'thud'}]:[])];
const back=p=>{const c1=1.35,c3=c1+1;return 1+c3*Math.pow(p-1,3)+c1*Math.pow(p-1,2)};
window.render=t=>{
  sls.forEach((s,i)=>{const a=T0+i*STEP,p=seg(t,a,a+ROT),ang=120*(p>0?back(p):0);
    s.style.transform=`translateZ(${-r}px) rotateY(${-ang}deg)`;
    [...s.children].forEach((f,k)=>{const fa=(k*120-ang)*Math.PI/180;
      f.querySelector('.sh').style.opacity=Math.min(.85,Math.abs(Math.sin(fa))*.9+(Math.cos(fa)<0?.6:0))})});
  const g=seg(t,.2,1.1);$('gl').style.backgroundPosition=`${120-g*140}% 0`;$('gl').style.opacity=g>0&&g<1?1:0;
  const br=eo(seg(t,TS-.5,TS+.4));q('.brand').style.opacity=br;$('cnt').style.opacity=br;
  $('cone').style.opacity=1-.55*eo(seg(t,TS-.4,TS+.8));
  if(ST){const p=seg(t,TS,TS+.16);ST.style.opacity=p*.92;ST.style.transform=`rotate(-13deg) scale(${2.4-1.4*eo(p)})`}};
""".replace('RR', str(R)).replace('PAPER_HOOK', PAPER).replace('FIT_HOOK', FIT_JS)
    return page(body, css, js)


STYLES6 = dict(gazete=gazete, gazete_tek=gazete_tek, prisma_xl=prisma_xl)
