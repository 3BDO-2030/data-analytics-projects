import pandas as pd, re, json
from collections import Counter
df=pd.read_csv('reviews_synthetic.csv')
DIAC=re.compile(r'[\u064B-\u0652\u0640]')
def norm(t):
    t=DIAC.sub('',str(t))                       # diacritics + tatweel
    t=re.sub('[إأآا]','ا',t); t=t.replace('ى','ي'); t=t.replace('ة','ه')
    t=re.sub(r'[!؟?.…،,]+',' ',t); t=re.sub(r'(.)\1{2,}',r'\1',t)  # repeated letters
    return re.sub(r'\s+',' ',t).strip()
df['clean']=df.text.map(norm)
POS=['ممتاز','سريع','مناسب','انصح','رائع','محترم','حلو','جميل','عاليه','ميعاد','هشتري تاني']
NEG=['سيء','اتاخر','غالي','مكسور','ضعيف','رديئه','متاخر','عيب','مش حلوه','مش هشتري','مش زي']
def score(t):
    s=sum(w in t for w in map(norm,POS))-sum(w in t for w in map(norm,NEG))
    if 'مش حلو' in t or 'مش هشتري' in t: s-=1
    return 'pos' if s>0 else 'neg' if s<0 else 'neu'
df['pred']=df.clean.map(score)
acc=(df.pred==df.true_label).mean()
print('accuracy vs my own labels (synthetic):',round(acc,3))
cm=pd.crosstab(df.true_label,df.pred); print(cm)
STOP=set(map(norm,['و','في','من','مع','علي','بس','كان','زي','ده','دي']))
words=Counter(w for t in df.clean for w in t.split() if w not in STOP and len(w)>2)
print(words.most_common(12))
by=df.groupby('category').pred.value_counts(normalize=True).unstack().fillna(0).round(2); print(by)
df[['review_id','category','text','clean','true_label','pred']].to_csv('reviews_analyzed.csv',index=False,encoding='utf-8-sig')
json.dump({'accuracy':acc,'top_words':words.most_common(12),'dist':df.pred.value_counts().to_dict()},open('results.json','w'),ensure_ascii=False,indent=1)
cm.to_csv('confusion.csv')
by.to_csv('sentiment_by_category.csv',encoding='utf-8-sig')
