from pathlib import Path
p=Path('src/bank.ts');s=p.read_text(encoding='utf8');s="import verified from './verified-questions.json';\n"+s;s=s.replace('export const bank:Question[] = [];', 'export const bank:Question[] = verified as Question[];');p.write_text(s,encoding='utf8')
