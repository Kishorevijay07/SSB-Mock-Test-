import verified from './verified-questions.json';
export type Question = { id:string; topic:string; text:string; options:{id:string;text:string}[]; correctOptionId:string; explanation:string; sourceType:'From PDF'|'Generated from PDF topic'; sourcePage?:number; sourceDocument?:string; answerKeyPage?:number; answerKeyStatus?:string; image?:string; keyDisagreement?:string };
// Populate only with reviewed items. Assessment stays locked until the bank passes validation.
export const bank:Question[] = verified as Question[];
export function validateBank(items:Question[]) {
 const errors:string[]=[];
 if(items.length!==100) errors.push(`Expected 100 questions; found ${items.length}.`);
 if(new Set(items.map(q=>q.id)).size!==items.length) errors.push('Question IDs must be unique.');
 if(new Set(items.map(q=>q.text.trim().toLowerCase().replace(/\s+/g,' ')+'|'+(q.image||'')+'|'+q.options.map(o=>o.text.trim().toLowerCase()).join('|'))).size!==items.length) errors.push('Question text must be unique.');
 for(const q of items) {
  if(!q.id||!q.topic||!q.text||!q.explanation||!q.sourceType) errors.push(`Missing fields: ${q.id}`);
  if(q.sourceType==='From PDF'&&!q.sourcePage) errors.push(`Missing source page: ${q.id}`);
  if(q.options.length<2||new Set(q.options.map(o=>o.id)).size!==q.options.length||q.options.filter(o=>o.id===q.correctOptionId).length!==1||q.options.some(o=>!o.text)) errors.push(`Invalid options: ${q.id}`);
  if(q.keyDisagreement) errors.push(`Unresolved answer key disagreement: ${q.id}`);
  if(q.image && !q.image.startsWith('/')) errors.push(`Invalid image path: ${q.id}`);
 }
 return errors;
}
