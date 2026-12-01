from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');key="Path('src/verified-questions.json').write_text"
extra='''add(13,30,'Analogies','Black is to White as Virtue is to',['Red','Wisdom','Vice','Power','Purity'],3,'Black and white are opposites, as are virtue and vice.')
add(22,32,'Odd one out','Which word does not belong to the same class as the others?',['Eye','Nose','Lip','Face','Forehead'],4,'Eye, nose, lip and forehead are parts of the face; face is the whole.')
add(30,34,'Analogies','Wealth is to Poverty as Health is to',['Hunger','Medicine','Weakness','Disease','Discomfort'],4,'Wealth and poverty contrast, as do health and disease.')
add(33,35,'Analogies','Speech is to Dumb as Writing is to',['Blind','Dumb','Illiterate','Uneducated','Foolish'],3,'The test pairs an inability to speak with an inability to write; “illiterate” is the closest offered choice.')
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
