"""Writes 400 SYNTHETIC Arabic product reviews from hand-written phrase templates (seed 5). Not real customer text."""
import random, pandas as pd
random.seed(5)
pos=['المنتج ممتاز وجودته عالية','التوصيل كان سريع جدا','سعره مناسب وأنصح به','التغليف رائع والخدمة محترمة','تجربة ممتازة وهشتري تاني','الخامة حلوة وشكله جميل','وصل في الميعاد وبحالة ممتازة']
neg=['المنتج سيء ومش زي الصور','التوصيل اتأخر كتير','السعر غالي بالنسبة للجودة','التغليف كان مكسور والخدمة ضعيفة','تجربة مش حلوة ومش هشتري تاني','الخامة رديئة واتقطع بسرعة','وصل متأخر وفيه عيب']
neu=['استلمت الطلب امبارح','المنتج عادي','الطلب وصل بعد يومين','المقاس متوسط','الشكل زي الوصف']
tails=['','',' شكرا ',' !!',' ... ',' جدااا',' والله']
cats=['إلكترونيات','ملابس','منزل','تجميل']
rows=[]
for i in range(400):
    k=random.choices(['pos','neg','neu'],[.5,.3,.2])[0]; src={'pos':pos,'neg':neg,'neu':neu}[k]
    t=random.choice(src)
    if random.random()<.3: t+=' و'+random.choice(src).replace('المنتج ','')
    t=t+random.choice(tails)
    if random.random()<.2: t=t.replace('ا','أ',1)          # alef variant noise
    if random.random()<.15: t=t.replace(' ','  ',1)         # double space
    if random.random()<.1: t=t.replace('ة','ه')            # ta marbuta / ha confusion
    if random.random()<.1: t=t.replace('جدا','جـــدا')       # tatweel
    rows.append([i+1,random.choice(cats),t,k])
pd.DataFrame(rows,columns=['review_id','category','text','true_label']).to_csv('reviews_synthetic.csv',index=False,encoding='utf-8-sig')
