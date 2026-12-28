from pathlib import Path
import hashlib,sys,re,csv,json
root=Path(__file__).resolve().parents[1]
manifest=root/'SHA256SUMS'
files=sorted((p for p in root.rglob('*') if p.is_file() and p!=manifest and '.git' not in p.parts), key=lambda p:p.relative_to(root).as_posix().lower())
def digest():
    return ''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n' for p in files)
if '--write' in sys.argv:
    manifest.write_bytes(digest().encode())
elif '--scan' in sys.argv:
    rules=[r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',r'(?<!\d)1[3-9]\d{9}(?!\d)',r'\b\d{17}[\dX]\b',r'(?i)[a-z]:[\\/]users[\\/]',r'AKIA[A-Z0-9]{16}',r'(?:sk-|ghp_)[\w-]{20,}',r'-----BEGIN (?:RSA |EC )?PRIVATE KEY',r'(?i)(?:password|api_key|token)\s*[:=]\s*["\x27]?[a-z0-9_-]{8,}']
    hits=[]
    for p in files+([manifest] if manifest.exists() else []):
        if p.suffix=='.png':
            raw=p.read_bytes()
            pos=8
            while pos<len(raw):
                size=int.from_bytes(raw[pos:pos+4],'big')
                tag=raw[pos+4:pos+8]
                if tag not in [b'IHDR',b'IDAT',b'IEND',b'sRGB',b'pHYs',b'gAMA',b'cHRM']:
                    hits.append((p.name,str(tag)))
                pos+=12+size
            continue
        for i,rule in enumerate(rules):
            if re.search(rule,p.read_text(encoding='utf-8-sig')):
                hits.append((p.name,i))
    print('PII and secret scan',len(rules),'patterns, text, available manifest and PNG chunk allowlist, hits',hits)
    assert not hits
else:
    assert manifest.read_bytes()==digest().encode(),'file list or digest mismatch'
    print('SHA256 OK',len(files),'files')


