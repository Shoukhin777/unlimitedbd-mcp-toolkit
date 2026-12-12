# UnlimitedBD MCP Toolkit

Created and owned by Shoukhin.

Expose three existing UnlimitedBD Labs retrieval and context utilities as read-only MCP tools over local standard input and output.

## Install and use

Use a new Python virtual environment and install the pinned official MCP SDK using `python -m pip install -r requirements.txt`. Launch from an MCP host that supports local stdio subprocesses. Set the host command to the environment Python interpreter, with the absolute server.py path as an argument. The server speaks MCP on stdout; it is not an interactive shell. No HTTP listener is started.

```sh
python server.py
```

## MCP tools

- `fuse_rankings`: example arguments `{"rankings": [{"id": "a", "documents": ["x", "y"]}, {"id": "b", "documents": ["y"]}], "k": 1}`
- `audit_index_freshness`: example arguments `{"sources": [{"id": "a", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}], "indexed": [], "required_model": "demo"}`
- `pack_context`: example arguments `{"context_limit": 1000, "reserved_tokens": 200, "per_source_cap": 500, "chunks": [{"id": "a", "source": "s", "tokens": 400, "score": 10}]}`

## Testing

`python -m unittest -v` runs core and actual subprocess MCP client tests; protocol tests are skipped if the SDK is not installed. Install the pinned dependency for complete verification.

## AI integration

Input: Caller-provided ranked lists, source/index digests, or context-budget records; each tool validates bounded inputs.

Output: Structured JSON results from reciprocal rank fusion, index freshness checks, and context packing.

Limitations: Local stdio only. No model calls, retrieval of private documents, network access, arbitrary filesystem reads or execution tools. Input metadata and returned IDs may be sensitive. MCP tool annotations are advisory, not authorization.

Read-only tool annotations are informational; trust and authorization are the operator’s responsibility. Use only authorized data and trusted local clients. No ChatGPT or Claude connection has been provisioned by this package.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Original source integration

- rank_fusion.py — original UnlimitedBD Labs reciprocal-rank-fusion implementation, copied unchanged; SHA-256 in metadata.
- index_freshness.py — original UnlimitedBD Labs retrieval-index-freshness-audit implementation, copied unchanged; SHA-256 in metadata.
- context_packing.py — original UnlimitedBD Labs context-budget-packer implementation, copied unchanged; SHA-256 in metadata.

## Search topics

#Mcp #ModelContextProtocol #Rag #AiAgents #Retrieval #ContextWindow #Python #UnlimitedbdLabs #Automation #OpenSource

## License

MIT. See LICENSE. The MCP SDK is installed separately and retains its own license.
