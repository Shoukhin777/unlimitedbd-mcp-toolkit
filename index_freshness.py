# Created and owned by Shoukhin.
"""Reconcile source and retrieval-index metadata."""
import argparse,json,re
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>256:raise ValueError("invalid identity")
    return x
def table(items,indexed=False):
    if not isinstance(items,list) or len(items)>100000:raise ValueError("invalid inventory")
    out={}
    for x in items:
        if not isinstance(x,dict):raise ValueError("invalid entry")
        i=ident(x.get("id"));digest=x.get("sha256")
        if i in out or not isinstance(digest,str) or not re.fullmatch(r"[a-f0-9]{64}",digest):raise ValueError("invalid or duplicate document")
        out[i]=(digest,ident(x.get("model")) if indexed else None)
    return out
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    model=ident(d.get("required_model"));source=table(d.get("sources"));index=table(d.get("indexed"),True)
    rows=[]
    for i in sorted(set(source)|set(index)):
        issues=[]
        if i not in source:issues.append("extra")
        elif i not in index:issues.append("missing")
        else:
            if index[i][0]!=source[i][0]:issues.append("stale_digest")
            if index[i][1]!=model:issues.append("wrong_model")
        rows.append({"id":i,"issues":issues,"current":not issues})
    return {"source_count":len(source),"indexed_count":len(index),"current_count":sum(r["current"] for r in rows),"documents":rows,"passed":bool(source) and all(r["current"] for r in rows)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as stream:r=audit(json.load(stream))
        print(json.dumps(r,indent=2,allow_nan=False));return 0 if r['passed'] else 1
    except (OSError,ValueError,OverflowError,RecursionError):p.error("invalid input inventory")
if __name__=="__main__":raise SystemExit(main())
