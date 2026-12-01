import json,pathlib
q=json.loads(pathlib.Path('src/verified-questions.json').read_text(encoding='utf8'))
assert len(q)==len({x['id'] for x in q})
assert len(q)==len({(x['text'].strip().lower(),x.get('image'),tuple(o['text'].strip().lower() for o in x['options'])) for x in q})
for x in q:
 assert sum(o['id']==x['correctOptionId'] for o in x['options'])==1
 assert x.get('sourcePage') and x.get('sourceDocument')
 assert x.get('answerKeyStatus') in ('Matched source key','Independently solved; printed key not located')
 if x.get('image'): assert pathlib.Path('public'+x['image']).is_file()
print(f'{len(q)} items, {sum(bool(x.get("image")) for x in q)} images; IDs, options and files valid')
