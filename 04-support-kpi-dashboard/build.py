"""SYNTHETIC customer-support tickets (seed 21) -> KPI table -> self-contained HTML dashboard."""
import numpy as np, pandas as pd, json
rng=np.random.default_rng(21)
n=6000
d=pd.Timestamp('2025-07-01')+pd.to_timedelta(rng.integers(0,180,n),unit='D')
ch=rng.choice(['Chat','Email','Phone'],n,p=[.45,.35,.2])
iss=rng.choice(['Billing','Login','Delivery','Product','Other'],n,p=[.22,.2,.28,.2,.1])
base={'Chat':6,'Email':180,'Phone':3}
frt=np.array([max(1,rng.gamma(2,base[c]/2)*(1.25 if i=='Billing' else 1)) for c,i in zip(ch,iss)])
res=frt+rng.gamma(2,[40 if c=='Chat' else 300 if c=='Email' else 25 for c in ch])
csat=np.clip(np.round(5-0.012*frt**0.6*3-rng.gamma(1.2,0.6,n)+rng.normal(0,.3,n)),1,5).astype(int)
df=pd.DataFrame({'date':d,'channel':ch,'issue':iss,'first_response_min':frt.round(1),'resolution_min':res.round(1),'csat':csat,'resolved_first_contact':rng.random(n)<np.where(np.array(iss)=='Login',.8,.65)})
df.to_csv('tickets_synthetic.csv',index=False)
df['month']=df.date.dt.strftime('%Y-%m')
M=df.groupby('month').agg(t=('csat','size'),csat=('csat','mean'),frt=('first_response_min','median'),fcr=('resolved_first_contact','mean'))
C=df.groupby('channel').agg(t=('csat','size'),csat=('csat','mean'),frt=('first_response_min','median'))
I=df.groupby('issue').agg(t=('csat','size'),csat=('csat','mean')).sort_values('t',ascending=False)
k={'tickets':len(df),'csat':round(df.csat.mean(),2),'frt':round(df.first_response_min.median(),1),'fcr':round(df.resolved_first_contact.mean()*100,1),'sat':round((df.csat>=4).mean()*100,1)}
json.dump({'kpi':k,'months':M.round(2).reset_index().to_dict('list'),'channels':C.round(2).reset_index().to_dict('list'),'issues':I.round(2).reset_index().to_dict('list')},open('kpis.json','w'),indent=1)
def bars(labels,vals,fmt,color='#1F3A5F',w=420):
    mx=max(vals); h=''
    for i,(l,v) in enumerate(zip(labels,vals)):
        bw=int(v/mx*(w-150)); h+=f'<text x="0" y="{i*30+18}" font-size="13">{l}</text><rect x="95" y="{i*30+5}" width="{bw}" height="18" fill="{color}" rx="3"/><text x="{100+bw}" y="{i*30+19}" font-size="12" fill="#333">{fmt(v)}</text>'
    return f'<svg width="{w}" height="{len(vals)*30+4}">{h}</svg>'
mm=M.reset_index(); W=440;H=190;xs=[40+i*(W-70)/(len(mm)-1) for i in range(len(mm))]
lo,hi=mm.csat.min()-.1,mm.csat.max()+.1; ys=[H-30-(v-lo)/(hi-lo)*(H-60) for v in mm.csat]
pts=' '.join(f'{x:.0f},{y:.0f}' for x,y in zip(xs,ys))
line=f'<svg width="{W}" height="{H}"><polyline points="{pts}" fill="none" stroke="#1F3A5F" stroke-width="3"/>'+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#1F3A5F"/><text x="{x-14:.0f}" y="{H-8}" font-size="11">{m[5:]}/{m[2:4]}</text><text x="{x-12:.0f}" y="{y-9:.0f}" font-size="11">{v:.2f}</text>' for x,y,m,v in zip(xs,ys,mm.month,mm.csat))+'</svg>'
card=lambda l,v:f'<div class="c"><div class="l">{l}</div><div class="v">{v}</div></div>'
html=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Support KPI Dashboard (synthetic sample)</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;margin:0;background:#f4f6fa;color:#222}}main{{max-width:1000px;margin:auto;padding:24px}}h1{{color:#1F3A5F;margin:0}}.note{{background:#fff3cd;border-radius:6px;padding:8px 12px;margin:12px 0;font-size:14px}}
.cards{{display:flex;gap:12px;flex-wrap:wrap}}.c{{flex:1;min-width:150px;background:#fff;border-radius:8px;padding:14px;box-shadow:0 1px 3px #0002;text-align:center}}.l{{font-size:13px;color:#666}}.v{{font-size:28px;font-weight:700;color:#1F3A5F}}
.g{{display:flex;gap:16px;flex-wrap:wrap;margin-top:16px}}.p{{background:#fff;border-radius:8px;padding:14px;box-shadow:0 1px 3px #0002;flex:1;min-width:300px;overflow-x:auto}}h2{{font-size:16px;margin:0 0 8px;color:#1F3A5F}}</style>
<main><h1>Customer Support KPI Dashboard</h1>
<div class="note">Personal sample project. Synthetic ticket data (6,000 tickets, Jul-Dec 2025) generated for practice. Not client work.</div>
<div class="cards">{card('Tickets',f"{k['tickets']:,}")}{card('Avg CSAT (1-5)',k['csat'])}{card('% satisfied (4-5)',f"{k['sat']}%")}{card('Median first response',f"{k['frt']} min")}{card('First-contact resolution',f"{k['fcr']}%")}</div>
<div class="g"><div class="p"><h2>Average CSAT by month</h2>{line}</div>
<div class="p"><h2>Tickets by issue type</h2>{bars(list(I.index),list(I.t),lambda v:f"{int(v):,}")}</div></div>
<div class="g"><div class="p"><h2>Median first response (min) by channel</h2>{bars(list(C.index),list(C.frt),lambda v:f"{v:.0f}")}</div>
<div class="p"><h2>Average CSAT by channel</h2>{bars(list(C.index),list(C.csat),lambda v:f"{v:.2f}",'#2E7D6B')}</div></div>
<p style="font-size:12px;color:#666">Built with Python and Pandas; charts are plain SVG. Code: build.py</p></main></html>'''
open('index.html','w').write(html); print(k); print(C.round(2)); print(I.round(2)); print(M.round(2))
