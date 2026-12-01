from pathlib import Path
p=Path('tools/verified_bank.py');s=p.read_text(encoding='utf8');key="Path('src/verified-questions.json').write_text"
extra='''add(6,19,'Visual analogy','Figures A and B are related. Which numbered figure has the same relationship to figure C?',['Figure 1','Figure 2','Figure 3','Figure 4','Figure 5'],1,'Rotate the three symbols in A by 180 degrees to obtain B. Applying the same rotation to C gives figure 1.')
out[-1]['image']='/oir/b06.png'
add(13,21,'Visual series','Which numbered figure comes next in the series?',['Figure 1','Figure 2','Figure 3','Figure 4','Figure 5'],3,'The groups have four rectangles then one triangle, three rectangles then two triangles, and two rectangles then three triangles.')
out[-1]['image']='/oir/b13.png'
add(2,29,'Visual series','Which numbered figure comes next in the series?',['Figure 1','Figure 2','Figure 3','Figure 4','Figure 5'],2,'Every other shape is a rectangle, while the intervening shapes alternate between triangle and circle.')
out[-1]['image']='/oir/c02.png'
'''
s=s.replace(key,extra+key);p.write_text(s,encoding='utf8')
p=Path('src/bank.ts');s=p.read_text(encoding='utf8');s=s.replace(" if(new Set(items.map(q=>q.id)).size!==items.length) errors.push('Question IDs must be unique.');", " if(new Set(items.map(q=>q.id)).size!==items.length) errors.push('Question IDs must be unique.');\n if(new Set(items.map(q=>q.text.trim().toLowerCase().replace(/\\s+/g,' '))).size!==items.length) errors.push('Question text must be unique.');")
p.write_text(s,encoding='utf8')
p=Path('src/main.tsx');s=p.read_text(encoding='utf8');s=s.replace("Promise.all(bank.filter(q=>q.image).map(q=>fetch(q.image!,{method:'HEAD'}).then(r=>r.ok).catch(()=>false)))", "Promise.all(bank.filter(q=>q.image).map(q=>new Promise<boolean>(resolve=>{const image=new Image();image.onload=()=>resolve(image.naturalWidth>0);image.onerror=()=>resolve(false);image.src=q.image!})))")
p.write_text(s,encoding='utf8')
