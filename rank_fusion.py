# Created and owned by Shoukhin.
"""Exact weighted reciprocal rank fusion over supplied rankings."""
import argparse,json
from fractions import Fraction
from collections import defaultdict

def integer(x,lo,hi):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>200:raise ValueError("invalid ID")
    return x
def fuse(d):
    if not isinstance(d,dict):raise ValueError("object required")
    c=integer(d.get("rank_constant",60),1,1000000);k=integer(d.get("k",10),1,10000);rows=d.get("rankings")
    if not isinstance(rows,list) or not 1<=len(rows)<=64:raise ValueError("invalid ranking inventory")
    scores=defaultdict(Fraction);counts=defaultdict(int);seen=set();total=0
    for row in rows:
        if not isinstance(row,dict):raise ValueError("invalid ranking")
        i=ident(row.get("id"));w=integer(row.get("weight",1),1,1000000);docs=row.get("documents")
        if i in seen or not isinstance(docs,list) or len(docs)>10000:raise ValueError("invalid or duplicate ranking")
        seen.add(i);ids=[ident(x) for x in docs];total+=len(ids)
        if len(set(ids))!=len(ids) or total>100000:raise ValueError("duplicate documents or ranking budget exceeded")
        for rank,name in enumerate(ids,1):
            scores[name]+=Fraction(w,c+rank);counts[name]+=1
    order=sorted(scores,key=lambda x:(-scores[x],x))[:k]
    return {"unique_documents":len(scores),"ranking_count":len(rows),"results":[{"id":i,"score":{"numerator":scores[i].numerator,"denominator":scores[i].denominator},"supporting_rankings":counts[i]} for i in order]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as stream:r=fuse(json.load(stream))
        print(json.dumps(r,indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError,RecursionError):p.error("invalid input inventory")
if __name__=="__main__":main()
