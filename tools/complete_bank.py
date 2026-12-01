import json
from pathlib import Path
p=Path('src/verified-questions.json'); q=json.loads(p.read_text(encoding='utf8'))
for x in q[61:]:
 x['id']=x['id'].replace('extract-','extract-set1to5-')
 if x['sourceQuestion'] in [173,174,175]: x['sourceQuestion']-=100
for x in q:
 if 'sourceDocument' not in x: x['sourceDocument']='All in ONE OIR booklet'
 x['answerKeyStatus']='Matched source key'
candidates=json.loads(Path('ocr/reviewed-candidates.json').read_text(encoding='utf8'))
selected=[x for x in candidates if x['sourcePage'] in [804,810,814,815,817,819] and x['id'] not in ['pdf-814-33','pdf-810-18']]
assert len(selected)==20
for x in selected:
 x['sourceDocument']='All in ONE OIR booklet'; x['answerKeyStatus']='Independently solved; printed key not located'; x.pop('printedKeyStatus',None); q.append(x)
assert len(q)==100 and len(set(x['id'] for x in q))==100
p.write_text(json.dumps(q,indent=2,ensure_ascii=False),encoding='utf8')
print('Questions:',len(q),'matched keys:',sum(x['answerKeyStatus']=='Matched source key' for x in q),'independently solved:',len(selected))
