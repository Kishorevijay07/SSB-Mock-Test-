from pathlib import Path
p=Path('src/bank.ts');s=p.read_text();s=s.replace("+'|'+(q.image||'')", "+'|'+(q.image||'')+'|'+q.options.map(o=>o.text.trim().toLowerCase()).join('|')");p.write_text(s)
p=Path('tools/check_partial.py');s=p.read_text();s=s.replace("(x['text'].strip().lower(),x.get('image'))", "(x['text'].strip().lower(),x.get('image'),tuple(o['text'].strip().lower() for o in x['options']))");p.write_text(s)
