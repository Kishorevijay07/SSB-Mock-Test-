from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');key="Path('src/verified-questions.json').write_text"
extra='''add(5,19,'Analogies','Gold is to Ornament as Wood is to',['Forest','Tree','Furniture','Saw-dust','Timber'],3,'Gold is a material used to make ornaments, as wood is used to make furniture.')
add(15,21,'Odd one out','Which word does not belong to the same class as the others?',['Hat','Head','Cap','Turban','Helmet'],2,'Head is a body part; the others are worn on the head.')
add(20,22,'Analogies','Fan is to Blades as Wheel is to',['Car','Machine','Spokes','Form','Motion'],3,'Blades are components of a fan; spokes are components of a wheel.')
add(26,24,'Analogies','Remembering is to Forgetting as Knowledge is to',['Foolish','Ignorance','Illiterate','Learned','Rustic'],2,'Remembering and forgetting are opposites, as are knowledge and ignorance.')
add(4,29,'Analogies','Medicine is to Doctor as Education is to',['Book','School','Teacher','University','Lesson'],3,'A doctor practices medicine; a teacher provides education.')
add(25,33,'Odd one out','Which word does not belong to the same class as the others?',['Desirable','Abominable','Detestable','Hateful','Offensive'],1,'Desirable is favourable; the other words express unfavourable qualities.')
add(7,42,'Word relationships','Which pair is different from the other pairs?',['Announce and Advertise','Hate and Detest','Declare and Cancel','Admire and Adore'],3,'Declare and cancel differ in meaning; the other pairs are similar in meaning.')
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
