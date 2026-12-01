from pathlib import Path
p=Path('public/oir/b06.svg');s=p.read_text(encoding='utf8').replace('<text x="235" y="320">IS TO</text>','');p.write_text(s,encoding='utf8')
for name in ['README.md','OCR_REVIEW.md']:
 p=Path(name);s=p.read_text(encoding='utf8');s=s.replace('31 questions','33 questions').replace('contains 31 questions','contains 33 questions').replace('Three use cropped source figures','Three use clean redrawings of source figures').replace('page 71, question 31','page 70, question 31').replace('Page 71, question 31','Page 70, question 31');p.write_text(s,encoding='utf8')
