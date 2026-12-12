from pathlib import Path
import gzip,json,hashlib,re
P=Path(__file__).resolve().parent
original=json.loads((P/'FREEZE.json').read_text());repair=json.loads((P/'FREEZE-wrapper-repair.json').read_text())
assert hashlib.sha256((P/'FREEZE.json').read_bytes()).hexdigest()==repair['original_freeze']
for path,sha in original.items():
 expected=repair.get(path,sha);assert hashlib.sha256((P/path).read_bytes()).hexdigest()==expected,path
for path,sha in json.loads((P/'results/first-outcome-hashes.json').read_text()).items():assert hashlib.sha256((P/path).read_bytes()).hexdigest()==sha,path
meta=json.loads((P/'website/index.json').read_text());raw=(P/'results/first-results.json').read_bytes();compressed=(P/'website/study.json.gz').read_bytes();assert hashlib.sha256(raw).hexdigest()==meta['first_results_sha256'];assert hashlib.sha256(compressed).hexdigest()==meta['compressed_sha256'];assert gzip.decompress(compressed)==raw
html=(P/'website/index.html').read_text();ids=re.findall(r'\bid="([^"]+)"',html);assert len(ids)==len(set(ids))
for href in re.findall(r'(?:href|src)="([^\"]+)"',html):
 if not href.startswith(('https:','http:','mailto:','#')):assert (P/'website'/href).is_file(),href
for asset in re.findall(r"url\(['\"]?([^)'\"]+)",(P/'website/style.css').read_text()):assert (P/'website'/asset).is_file(),asset
manifest=json.loads((P/'publication-manifest.json').read_text())['runtime_files'];actual={str(f.relative_to(P/'website')) for f in (P/'website').rglob('*') if f.is_file()};assert actual==set(manifest)
for path,sha in manifest.items():assert hashlib.sha256((P/'website'/path).read_bytes()).hexdigest()==sha,path
print('Frozen input/methods, first outcomes, lossless public projection, assets and runtime manifest pass.')
