# Created and owned by Shoukhin.
"""Read-only wrappers around original UnlimitedBD Labs algorithms."""
import rank_fusion,index_freshness,context_packing

def fuse(rankings,k=10,rank_constant=60):
    return rank_fusion.fuse({"rankings":rankings,"k":k,"rank_constant":rank_constant})
def freshness(sources,indexed,required_model):
    return index_freshness.audit({"sources":sources,"indexed":indexed,"required_model":required_model})
def pack(context_limit,reserved_tokens,per_source_cap,chunks):
    return context_packing.pack({"context_limit":context_limit,"reserved_tokens":reserved_tokens,"per_source_cap":per_source_cap,"chunks":chunks})
