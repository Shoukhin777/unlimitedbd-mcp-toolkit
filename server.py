# Created and owned by Shoukhin.
from typing import Any
from pydantic import StrictInt
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
import core
mcp=MCPServer("unlimitedbd-mcp-toolkit",version="0.1.0",instructions="Read-only calculations on caller-supplied synthetic or authorized data.")
READ=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
@mcp.tool(annotations=READ,structured_output=True)
def fuse_rankings(rankings:list[dict[str,Any]],k:StrictInt=10,rank_constant:StrictInt=60)->dict[str,Any]:
    """Combine ranked document IDs using weighted reciprocal rank fusion."""
    return core.fuse(rankings,k,rank_constant)
@mcp.tool(annotations=READ,structured_output=True)
def audit_index_freshness(sources:list[dict[str,Any]],indexed:list[dict[str,Any]],required_model:str)->dict[str,Any]:
    """Compare declared source digests with index metadata and required model."""
    return core.freshness(sources,indexed,required_model)
@mcp.tool(annotations=READ,structured_output=True)
def pack_context(context_limit:StrictInt,reserved_tokens:StrictInt,per_source_cap:StrictInt,chunks:list[dict[str,Any]])->dict[str,Any]:
    """Pack relevance-ranked chunks using supplied token counts and caps."""
    return core.pack(context_limit,reserved_tokens,per_source_cap,chunks)
if __name__=="__main__":mcp.run(transport="stdio")
