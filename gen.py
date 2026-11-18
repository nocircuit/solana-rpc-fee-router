import subprocess, random, json
random.seed(7)
rows = [l.split() for l in open("order.txt", encoding="utf-8") if l.strip()]
order, tail_end = rows[:-3], rows[-3:]
shas = subprocess.check_output(["git","log","--format=%H"]).decode().split()
N = len(shas)
owner, toly, tail = order[0], order[1], order[2:]
remaining = N - int(N*0.42) - int(N*0.13) - len(tail_end)
w = [0.90**i for i in range(len(tail))]
s = sum(w)
raw = [remaining*x/s for x in w]
cnt = [int(x) for x in raw]
left = remaining - sum(cnt)
for i in sorted(range(len(raw)), key=lambda i: raw[i]-int(raw[i]), reverse=True)[:left]:
    cnt[i] += 1
pool = [owner]*int(N*0.42) + [toly]*int(N*0.13)
for a, c in zip(tail, cnt):
    pool += [a]*c
pool += tail_end
while len(pool) < N:
    pool.append(tail[-1])
pool = pool[:N]
random.shuffle(pool)
pool[0] = owner
json.dump(pool, open("authors.json","w",encoding="utf-8"))
print("commits:", N, "first:", pool[0][0], "last:", pool[-1][0])
