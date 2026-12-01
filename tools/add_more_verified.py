from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');key="Path('src/verified-questions.json').write_text"
extra='''add(35,7,'Number patterns','How many 4s come just after 9 in the following numbers? 4 9 4 3 9 2 4 9 1 2 9 4 5 7 3 8 9 3 2 1 4 9 4 1 9 4 3 4 9',['2','5','6','4'],4,'The adjacent pair 9, 4 occurs four times.')
add(11,44,'Word rearrangement','Which choice is the last letter of the arranged word from the jumbled spelling G I G N I R B N?',['R','I','G','N'],3,'The letters rearrange to BRINGING, which ends in G.')
add(13,44,'Word relationships','Which pair is different from the other pairs?',['Hunt and Explore','Pursue and Follow','Investigate and Probe','Search and Secret'],4,'The first three pairs have similar meanings; search and secret do not.')
add(23,49,'Odd one out','Which word does not belong to the same class as the others?',['Dove','Crow','Pigeon','Sparrow','Hawk'],5,'A hawk is a bird of prey; the others are not raptors.')
add(27,51,'Number patterns','If 4 × 3 = 34, 17 × 98 = 8971, and 25 × 12 = 2152, then 28 × 35 = ?',['5832','3528','3285','5382'],4,'Reverse the order of the digits of the second number and then the first: 35 becomes 53 and 28 becomes 82.')
add(31,53,'Odd one out','Which word does not belong to the same class as the others?',['Work','Labour','Rest','Task','Toil'],3,'Rest is the absence of work; the other words relate to work.')
add(41,58,'Analogies','THIS is to THAT as NEAR is to',['THOSE','THESE','FAR','CLEAR','CLOSE'],3,'This and that contrast proximity and distance, as do near and far.')
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
