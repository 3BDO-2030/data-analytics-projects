import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, json
raw=pd.read_csv('raw_sales_synthetic.csv'); log={'raw_rows':len(raw)}
df=raw.copy()
log['duplicate_rows_removed']=int(df.duplicated().sum()); df=df.drop_duplicates()
def pdate(s):
    s=str(s)
    if '-' in s and s[4]=='-': return pd.to_datetime(s,format='%Y-%m-%d')
    if '/' in s: return pd.to_datetime(s,format='%d/%m/%Y')
    return pd.to_datetime(s,format='%d-%b-%Y')
df['order_date']=df.order_date.map(pdate)
df['city']=df.city.str.strip().str.title().replace({'Alexandra':'Alexandria','Mansoora':'Mansoura'})
df['category']=df.category.str.strip().str.title()
df['unit_price']=df.unit_price.astype(str).str.replace('$','',regex=False).astype(float)
log['missing_channel_filled_unknown']=int(df.channel.isna().sum()); df['channel']=df.channel.fillna('Unknown')
log['negative_quantity_rows_removed']=int((df.quantity<0).sum()); df=df[~(df.quantity<0)]
log['missing_quantity_rows_removed']=int(df.quantity.isna().sum()); df=df.dropna(subset=['quantity'])
df['quantity']=df.quantity.astype(int)
df['revenue']=(df.unit_price*df.quantity*(1-df.discount)).round(2)
df['month']=df.order_date.dt.to_period('M').dt.to_timestamp()
log['clean_rows']=len(df); print(log)
json.dump(log,open('cleaning_log.json','w'),indent=1)
df.drop(columns='month').to_csv('clean_sales.csv',index=False)
# KPIs
rev=df.revenue.sum(); orders=df.order_id.nunique(); aov=rev/orders
mon=df.groupby('month').revenue.sum(); cat=df.groupby('category').revenue.sum().sort_values(ascending=False)
city=df.groupby('city').revenue.sum().sort_values(ascending=False); ch=df.groupby('channel').revenue.sum()
kp={'rev':rev,'orders':orders,'aov':aov,'best_month':mon.idxmax().strftime('%B'),'best_month_rev':mon.max(),'top_cat':cat.index[0],'top_cat_share':cat.iloc[0]/rev,'top_city':city.index[0],'online_share':ch.get('Online',0)/rev,'ndq':(mon.loc['2025-11-01':].sum()/rev)}
print(kp); json.dump({k:(float(v) if not isinstance(v,str) else v) for k,v in kp.items()},open('kpis.json','w'),indent=1)
# Excel
with pd.ExcelWriter('retail_sales_dashboard.xlsx',engine='xlsxwriter',datetime_format='yyyy-mm-dd') as xw:
    wb=xw.book
    H=wb.add_format({'bold':1,'font_color':'white','bg_color':'#1F3A5F','border':1})
    T=wb.add_format({'bold':1,'font_size':18,'font_color':'#1F3A5F'})
    KL=wb.add_format({'font_size':9,'font_color':'#555','align':'center','bg_color':'#EEF2F7'})
    KV=wb.add_format({'bold':1,'font_size':16,'align':'center','bg_color':'#EEF2F7','font_color':'#1F3A5F'})
    ws=wb.add_worksheet('Dashboard'); xw.sheets['Dashboard']=ws
    ws.hide_gridlines(2); ws.write('A1','Retail Sales Dashboard (synthetic sample data)',T)
    ws.write('A2','Personal sample project. Data is synthetic, generated for practice. Not client work.')
    cards=[('Total revenue',f'${rev:,.0f}'),('Orders',f'{orders:,}'),('Avg order value',f'${aov:,.2f}'),('Best month',kp['best_month']),('Top category',kp['top_cat'])]
    for i,(l,v) in enumerate(cards):
        c=i*3; ws.merge_range(3,c,3,c+2,l,KL); ws.merge_range(4,c,4,c+2,v,KV)
    ws.set_row(4,28)
    # chart data sheet
    cd=wb.add_worksheet('ChartData')
    for j,(name,s) in enumerate([('Month',mon.rename(lambda x:x.strftime('%b %Y'))),('Category',cat),('City',city),('Channel',ch)]):
        cd.write(0,j*3,name,H); cd.write(0,j*3+1,'Revenue',H)
        for i,(k,v) in enumerate(s.items()): cd.write(i+1,j*3,k); cd.write(i+1,j*3+1,round(float(v),2))
    def ch_(kind,title,col,n,pos,**kw):
        c=wb.add_chart({'type':kind}); L=col
        c.add_series({'categories':['ChartData',1,L,n,L],'values':['ChartData',1,L+1,n,L+1],'fill':{'color':'#1F3A5F'},**kw})
        c.set_title({'name':title}); c.set_legend({'none':True}) if kind!='pie' else None
        c.set_size({'width':470,'height':270}); ws.insert_chart(pos,c)
    ch_('line','Revenue by month',0,len(mon),'A8',line={'color':'#1F3A5F','width':2.5})
    ch_('column','Revenue by category',3,len(cat),'H8')
    ch_('bar','Revenue by city',6,len(city),'A23')
    ch_('pie','Revenue by channel',9,len(ch),'H23')
    ws.set_column(0,14,11)
    df.drop(columns='month').to_excel(xw,'Clean Data',index=False)
    raw.to_excel(xw,'Raw Data',index=False)
    pd.Series(log).rename('count').to_frame().reset_index().rename(columns={'index':'step'}).to_excel(xw,'Cleaning Log',index=False)
    for n in ['Clean Data','Raw Data','Cleaning Log']:
        xw.sheets[n].set_column(0,9,15); xw.sheets[n].freeze_panes(1,0)
# PNG preview
fig,ax=plt.subplots(2,2,figsize=(11,7)); fig.suptitle('Retail Sales Dashboard (synthetic sample data)',fontweight='bold')
mon.plot(ax=ax[0,0],color='#1F3A5F',marker='o'); ax[0,0].set_title('Revenue by month'); ax[0,0].set_xlabel('')
cat.plot.bar(ax=ax[0,1],color='#1F3A5F'); ax[0,1].set_title('Revenue by category'); ax[0,1].tick_params(axis='x',rotation=0); ax[0,1].set_xlabel('')
city.sort_values().plot.barh(ax=ax[1,0],color='#1F3A5F'); ax[1,0].set_title('Revenue by city'); ax[1,0].set_ylabel('')
ch.plot.pie(ax=ax[1,1],autopct='%1.0f%%'); ax[1,1].set_title('Revenue by channel'); ax[1,1].set_ylabel('')
plt.tight_layout(); plt.savefig('dashboard_preview.png',dpi=110); plt.savefig('dashboard_preview.svg')
