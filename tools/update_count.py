from pathlib import Path
for name in ['README.md','OCR_REVIEW.md']:
 p=Path(name);s=p.read_text(encoding='utf8').replace('33 questions','34 questions').replace('Three use clean redrawings of source figures','Four use diagrams: three clean redrawings and one unmarked crop from the source');p.write_text(s,encoding='utf8')
