import json,difflib
q=json.load(open('src/verified-questions.json',encoding='utf8'))
for i,a in enumerate(q):
 for b in q[i+1:]:
  r=difflib.SequenceMatcher(None,a['text'].lower(),b['text'].lower()).ratio()
  if r>.80: print(round(r,2),a['id'],b['id'])
