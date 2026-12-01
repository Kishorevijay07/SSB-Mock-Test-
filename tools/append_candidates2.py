from pathlib import Path
p=Path('tools/review_candidates.py');s=p.read_text(encoding='utf8'); key="Path('ocr/reviewed-candidates.json').write_text"
extra='''add(24,68,'Synonyms','Choose the word that replaces “assist” without changing the sense: Will you kindly assist at this critical moment.',['Defend','Pay','Aid','Pray'],3,'Aid means assist or help.')
add(30,70,'Dictionary order','Which word comes last in the dictionary?',['Hop','Hope','Hook','Home'],2,'Hope follows Hop, Hook and Home alphabetically.')
add(32,70,'Synonyms','Choose the word that replaces “trustworthy” without changing the sense: My servant is a trustworthy lad.',['Dependable','Anxious','Confident','Desirable'],1,'A trustworthy person is dependable.')
add(34,71,'Dictionary order','Which word comes last in the dictionary?',['Intersect','Interrupt','Knife','Have'],3,'Knife begins with K, after H and I.')
add(35,71,'Arithmetic','The number which is greater by 2 than 4/5 of 55 is',['23','42','31','46'],4,'Four-fifths of 55 is 44; adding 2 gives 46.')
add(36,71,'Dictionary order','Which word comes last in the dictionary?',['Bug','Legacy','Native','Stampede'],4,'Stampede begins with S, after B, L and N.')
add(37,71,'Dictionary order','Which word comes last in the dictionary?',['Lawn','Bubble','Demonstrate','Napkin'],4,'Napkin begins with N, after B, D and L.')
add(38,71,'Arithmetic','A man has a big bag containing nine small bags, each containing three very small purses. Each small purse has three paise. What is the total money?',['30 paise','9 paise','81 paise','54 paise'],3,'There are 9 × 3 purses, each with 3 paise: 81 paise.')
add(23,80,'Synonyms','Choose the word that replaces “hate” without changing the sense: He advised to hate the immoral persons.',['Mice','Detest','Resist','Rebel'],2,'Detest means hate intensely.')
add(24,80,'Arithmetic','Two inkpots cost as much as three books, and seven books cost the same as three days’ wages of a labourer. His daily wage is 196 paisa. What is the cost of one inkpot?',['198 paisa','120 paisa','14 paisa','126 paisa'],4,'Seven books cost 3 × 196 = 588 paisa, so one book costs 84 and one inkpot costs 3 × 84 ÷ 2 = 126 paisa.')
add(25,80,'Synonyms','Choose the word that replaces “adequate” without changing the sense: He shall make adequate arrangement for your departure.',['accurate','sufficient','alike','against'],2,'Adequate means sufficient for the purpose.')
add(25,33,'Odd one out','Which word does not belong to the same class as the others?',['Desirable','Abominable','Detestable','Hateful','Offensive'],1,'Desirable is favourable, while the other words express an unfavourable quality.')
add(7,42,'Word relationships','Which pair is different from the other pairs?',['Announce and Advertise','Hate and Detest','Declare and Cancel','Admire and Adore'],3,'Declare and cancel contrast in meaning; the other pairs have similar meanings.')
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
