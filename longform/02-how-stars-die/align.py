# sentence timings per voice part (-> segs.json): split the TTS text on its <#x#> pauses and match every pause
# to a silence in the mp3 with dynamic programming (speech length ~ text length, long pause ~ long silence)
import json, re, subprocess, sys
out = []
for i in range(5):
    txt = json.load(open(f"voice/tts{i}.json"))["text"]
    parts = re.split(r"(<#[0-9.]+#>)", txt)
    chunks, pauses = [], []
    for p in parts:
        m = re.fullmatch(r"<#([0-9.]+)#>", p)
        if m: pauses.append(float(m.group(1)))
        elif p.strip(): chunks.append(p.strip())
    pauses = pauses[1:]                                   # first marker is the lead-in
    log = subprocess.run(["ffmpeg", "-nostats", "-i", f"voice/part{i}.mp3", "-af", "silencedetect=noise=-35dB:d=0.15",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                f"voice/part{i}.mp3"], capture_output=True, text=True).stdout)
    t_start = en[0] if st and st[0] < 0.05 else 0.0
    t_end = st[-1] if st and en[-1] >= dur - 0.05 else dur
    sil = [(s, e) for s, e in zip(st, en) if s > t_start + 0.3 and e < t_end - 0.3]
    L = [len(c) for c in chunks]
    rate = (t_end - t_start - sum(pauses)) / sum(L)       # seconds per character
    N, M = len(chunks), len(sil)
    INF = 1e18
    # node j = silence index (boundary after chunk k). cost[k][j]
    def seg_cost(a, b, k):                                # speech from a to b for chunk k
        exp = rate * L[k]; return ((b - a - exp) / (0.25 * exp + 0.6)) ** 2
    def sil_cost(j, k):
        s, e = sil[j]; return 1.5 * ((e - s) - (pauses[k] + 0.25)) ** 2 / 0.1
    C = [[INF] * M for _ in range(N - 1)]; P = [[-1] * M for _ in range(N - 1)]
    for j in range(M):
        C[0][j] = seg_cost(t_start, sil[j][0], 0) + sil_cost(j, 0)
    for k in range(1, N - 1):
        for j in range(k, M):
            best, bp = INF, -1
            for q in range(max(0, j - 12), j):
                if C[k - 1][q] < INF:
                    v = C[k - 1][q] + seg_cost(sil[q][1], sil[j][0], k)
                    if v < best: best, bp = v, q
            C[k][j] = best + sil_cost(j, k); P[k][j] = bp
    fin = [(C[N - 2][j] + seg_cost(sil[j][1], t_end, N - 1), j) for j in range(M)] if N > 1 else []
    path = []
    if fin:
        _, j = min(fin)
        for k in range(N - 2, -1, -1): path.append(j); j = P[k][j]
        path.reverse()
    b0 = [t_start] + [sil[j][1] for j in path]; b1 = [sil[j][0] for j in path] + [t_end]
    for k, c in enumerate(chunks):
        out.append({"part": i, "t0": round(b0[k], 2), "t1": round(b1[k], 2), "text": c})
json.dump(out, open("segs.json", "w"), indent=0)
for n, s in enumerate(out): print(n, s["part"], s["t0"], s["t1"], f'{(s["t1"]-s["t0"])/max(1,len(s["text"]))*100:.1f}', s["text"][:70])
