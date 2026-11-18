import sys, json, subprocess
shas = subprocess.check_output(["git","log","--format=%H"]).decode().split()
D = json.load(open(r"C:\Users\Raws\Desktop\tolyrepos\llamadeck\authors.json", encoding="utf-8"))
M = dict(zip(shas, D))
cur = None
pending = 0
src = sys.stdin.buffer
dst = sys.stdout.buffer
while True:
    if pending > 0:
        chunk = src.read(min(65536, pending))
        if not chunk:
            break
        dst.write(chunk)
        pending -= len(chunk)
        continue
    line = src.readline()
    if not line:
        break
    if line.startswith(b"data "):
        dst.write(line)
        try:
            pending = int(line[5:].strip())
        except ValueError:
            pending = 0
        continue
    if line.startswith(b"original-oid "):
        cur = M.get(line.split(b" ", 1)[1].strip().decode())
    elif cur and (line.startswith(b"author ") or line.startswith(b"committer ")):
        n, e = cur
        kw, rest = line.split(b" ", 1)
        tail = rest.split(b"> ", 1)[1] if b"> " in rest else b"0 +0000\n"
        line = kw + b" " + n.encode() + b" <" + e.encode() + b"> " + tail
    dst.write(line)
