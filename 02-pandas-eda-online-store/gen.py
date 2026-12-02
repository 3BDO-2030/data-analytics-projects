"""SYNTHETIC online store data (seed 7). No real people: customer ids only."""
import numpy as np, pandas as pd
rng=np.random.default_rng(7)
nc=1500
cust=pd.DataFrame({'customer_id':[f'C{i:04d}' for i in range(nc)],
 'signup_date':pd.Timestamp('2024-01-01')+pd.to_timedelta(rng.integers(0,700,nc),unit='D'),
 'city':rng.choice(['Cairo','Alexandria','Giza','Mansoura','Tanta','Assiut'],nc,p=[.32,.2,.15,.12,.11,.10]),
 'acq_channel':rng.choice(['Social','Search','Referral','Direct'],nc,p=[.4,.25,.15,.2])})
rows=[];oid=1
cats={'Electronics':(10,120),'Home':(6,60),'Fashion':(8,80),'Beauty':(5,50),'Books':(3,25)}
for _,c in cust.iterrows():
    k=rng.poisson(2.2 if c.acq_channel in('Referral','Direct') else 1.5)
    for _ in range(k):
        d=c.signup_date+pd.Timedelta(days=int(rng.exponential(120)))
        if d>pd.Timestamp('2025-12-31'): continue
        cat=rng.choice(list(cats),p=[.25,.2,.25,.15,.15]); lo,hi=cats[cat]
        rows.append([f'O{oid:05d}',c.customer_id,d,cat,round(float(rng.uniform(lo,hi)),2),int(rng.integers(1,4)),rng.choice(['Card','Cash on delivery','Wallet'],p=[.45,.4,.15]),bool(rng.random()<(.12 if cat=='Fashion' else .06))]);oid+=1
orders=pd.DataFrame(rows,columns=['order_id','customer_id','order_date','category','unit_price','quantity','payment','returned'])
cust.to_csv('customers.csv',index=False); orders.to_csv('orders.csv',index=False); print(len(cust),len(orders))
