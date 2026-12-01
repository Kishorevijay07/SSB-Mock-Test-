from pathlib import Path
p=Path('src/main.tsx');s=p.read_text(encoding='utf8');s=s.replace("ssb-oir-attempt-v1","ssb-oir-attempt-v2");s=s.replace("100-Object.keys(attempt?.answers||{}).length} unanswered questions", "100-answered} unanswered questions");p.write_text(s,encoding='utf8')
