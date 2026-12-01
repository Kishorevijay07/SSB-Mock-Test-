from pathlib import Path
p=Path('src/bank.ts');s=p.read_text();s=s.replace("q.text.trim().toLowerCase().replace(/\\s+/g,' ')","q.text.trim().toLowerCase().replace(/\\s+/g,' ')+'|'+(q.image||'')");p.write_text(s)
