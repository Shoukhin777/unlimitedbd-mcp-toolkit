# Created and owned by Shoukhin.
"""Deterministic whole-chunk context packing without model calls."""
import argparse,json
def integer(x,lo,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>200:raise ValueError("invalid identifier")
    return x
def pack(d):
    if not isinstance(d,dict):raise ValueError("object required")
    limit=integer(d.get("context_limit"),1);reserved=integer(d.get("reserved_tokens"),0,limit)
    cap=integer(d.get("per_source_cap"),1);chunks=d.get("chunks")
    if not isinstance(chunks,list) or len(chunks)>100000:raise ValueError("invalid chunks")
    items=[];seen=set()
    for c in chunks:
        if not isinstance(c,dict):raise ValueError("invalid chunk")
        i=ident(c.get("id"));s=ident(c.get("source"))
        if i in seen:raise ValueError("duplicate chunk")
        seen.add(i);items.append((integer(c.get("score"),-10**12),i,s,integer(c.get("tokens"),1)))
    selected=[];excluded=[];used=0;sources={};available=limit-reserved
    for score,i,s,n in sorted(items,key=lambda x:(-x[0],x[1])):
        if used+n>available:reason="context_budget"
        elif sources.get(s,0)+n>cap:reason="source_cap"
        else:
            selected.append(i);used+=n;sources[s]=sources.get(s,0)+n;continue
        excluded.append({"id":i,"reason":reason})
    return {"context_limit":limit,"reserved_tokens":reserved,"available_tokens":available,"used_tokens":used,
            "remaining_tokens":available-used,"per_source_tokens":dict(sorted(sources.items())),"selected":selected,"excluded":excluded}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=pack(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid context inventory")
if __name__=="__main__":main()
