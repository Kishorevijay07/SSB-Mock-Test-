from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');key="Path('src/verified-questions.json').write_text"
extra='''add(37,56,'Number patterns','If 3 × 2 = 94, 4 × 1 = 161, 4 × 5 = 1625, 9 × 8 = 8164, and 7 × 6 = 4936, then 2 × 2 = ?',['4884','11','44','486'],3,'Write the square of each number in order: 2 squared is 4 and 2 squared is 4, giving 44.')
add(47,59,'Coding','If UGDC means WIFE, QFMPR means',['SHORT','SHARP','QUICK','SHORE','RIVAL'],1,'Move each letter forward two places: Q F M P R becomes S H O R T.')
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
