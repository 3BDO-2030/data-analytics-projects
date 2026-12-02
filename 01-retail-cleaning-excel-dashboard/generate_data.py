"""Creates a SYNTHETIC messy retail sales export (seed fixed). No real customers or companies."""
import numpy as np, pandas as pd
rng=np.random.default_rng(42)
N=4000
cats={'Electronics':(['Headphones','Power Bank','Smart Watch','Phone Case'],(8,90)),
      'Home':(['Desk Lamp','Storage Box','Coffee Mug Set','Wall Clock'],(5,45)),
      'Fashion':(['T-Shirt','Sneakers','Backpack','Cap'],(6,70)),
      'Beauty':(['Face Cream','Perfume','Hair Dryer','Soap Set'],(4,60))}
cities=['Cairo','Alexandria','Giza','Mansoura','Tanta','Aswan']
chan=['Online','Store','Phone']
rows=[]
start=pd.Timestamp('2025-01-01')
for i in range(N):
    c=rng.choice(list(cats)); p=rng.choice(cats[c][0]); lo,hi=cats[c][1]
    d=start+pd.Timedelta(days=int(rng.integers(0,365)))
    m=d.month; w=1+0.35*(m in (11,12))  # seasonality
    price=round(float(rng.uniform(lo,hi)),2)
    q=int(rng.integers(1,5)); 
    rows.append([f'ORD-{10000+i}',d,c,p,rng.choice(cities,p=[.3,.2,.15,.12,.12,.11]),
                 rng.choice(chan,p=[.5,.35,.15]),price,q,round(float(rng.choice([0,0,0,.05,.1,.15])),2)])
df=pd.DataFrame(rows,columns=['order_id','order_date','category','product','city','channel','unit_price','quantity','discount'])
# seasonality: duplicate-free extra Nov/Dec orders
extra=df[df.order_date.dt.month.isin([11,12])].sample(500,random_state=1).copy()
extra['order_id']=[f'ORD-{20000+i}' for i in range(len(extra))]
df=pd.concat([df,extra],ignore_index=True)
# --- inject mess ---
m=df.copy()
fmt=rng.choice(['%Y-%m-%d','%d/%m/%Y','%d-%b-%Y'],size=len(m))
m['order_date']=[d.strftime(f) for d,f in zip(m.order_date,fmt)]
m['city']=[ (v.lower() if r<.1 else v.upper() if r<.15 else ' '+v+' ' if r<.2 else v) for v,r in zip(m.city,rng.random(len(m)))]
m['city']=m['city'].replace({'cairo':'Cairo','mansoura':'Mansoura'}) if False else m['city']
typo={'Alexandria':'Alexandra','Mansoura':'Mansoora','Cairo':'Cairo'}
idx=rng.choice(len(m),120,replace=False)
m.loc[idx,'city']=[typo.get(str(v).strip().title(),v) for v in m.loc[idx,'city']]
m['category']=[ v.lower() if r<.08 else v for v,r in zip(m.category,rng.random(len(m)))]
m['unit_price']=m.unit_price.astype(object)
pi=rng.choice(len(m),200,replace=False); m.loc[pi,'unit_price']=[f'${v}' for v in m.loc[pi,'unit_price']]
m.loc[rng.choice(len(m),150,replace=False),'channel']=np.nan
m.loc[rng.choice(len(m),90,replace=False),'quantity']=np.nan
m.loc[rng.choice(len(m),12,replace=False),'quantity']=-1
dups=m.sample(160,random_state=3); m=pd.concat([m,dups],ignore_index=True).sample(frac=1,random_state=5).reset_index(drop=True)
m.to_csv('raw_sales_synthetic.csv',index=False)
print(m.shape)
