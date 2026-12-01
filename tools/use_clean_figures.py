from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');s=s.replace('/oir/b06.png','/oir/b06.svg').replace('/oir/b13.png','/oir/b13.svg').replace('/oir/c02.png','/oir/c02.svg');p.write_text(s,encoding='utf8')
