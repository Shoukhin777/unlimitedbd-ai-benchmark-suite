# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def number(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid number")
    return x
def items(x,limit=10000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import hashlib,time,statistics
def workload(kind,n):
    h=hashlib.sha256()
    if kind=="text-index":
        for i in range(n):
            words=("sample document "+str(i%101)+" text token").casefold().split()
            h.update(("|".join(sorted(set(words)))+"\n").encode())
    elif kind=="hash-chain":
        state=b"unlimitedbd-synthetic"
        for i in range(n):state=hashlib.sha256(state+i.to_bytes(8,"big")).digest()
        h.update(state)
    else:raise ValueError("unknown workload")
    return h.hexdigest()
def run(d):
    k=ident(d["workload"]);n=number(d["iterations"],1,100000);r=number(d["repeats"],1,20);w=number(d["warmup"],0,5)
    if n*(r+w)>1000000:raise ValueError("work budget exceeded")
    expected=workload(k,n)
    for _ in range(w):workload(k,n)
    elapsed=[]
    for _ in range(r):
        t=time.perf_counter_ns();actual=workload(k,n);dt=time.perf_counter_ns()-t
        if actual!=expected:raise ValueError("inconsistent digest")
        elapsed.append(dt)
    return {"workload":k,"iterations":n,"elapsed_ns":elapsed,"median_ns":statistics.median(elapsed),"minimum_ns":min(elapsed),"digest":expected}
