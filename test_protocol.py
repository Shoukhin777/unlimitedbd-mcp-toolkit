# Created and owned by Shoukhin.
import unittest,sys,json
from pathlib import Path
try:
    from mcp import Client,StdioServerParameters
except ImportError:
    Client=None

def params():
    return StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("server.py"))]+[],cwd=str(Path(__file__).parent))

@unittest.skipIf(Client is None,"MCP SDK dependency unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.list_tools()
            self.assertEqual(set(t.name for t in result.tools),set(["fuse_rankings","audit_index_freshness","pack_context"]))
            self.assertTrue(all(t.annotations.read_only_hint is True and t.annotations.destructive_hint is False for t in result.tools))
    async def test_call_1(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("fuse_rankings",json.loads("{\"rankings\":[{\"id\":\"a\",\"documents\":[\"x\",\"y\"]},{\"id\":\"b\",\"documents\":[\"y\"]}],\"k\":1}"))
            self.assertFalse(result.is_error)
            data=result.structured_content
            self.assertIsInstance(data,dict)
            self.assertEqual(data["results"][0]["id"],"y")
    async def test_call_2(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("audit_index_freshness",json.loads("{\"sources\":[{\"id\":\"a\",\"sha256\":\"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\"}],\"indexed\":[],\"required_model\":\"demo\"}"))
            self.assertFalse(result.is_error)
            data=result.structured_content
            self.assertIsInstance(data,dict)
            self.assertFalse(data["passed"])
    async def test_call_3(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("pack_context",json.loads("{\"context_limit\":1000,\"reserved_tokens\":200,\"per_source_cap\":500,\"chunks\":[{\"id\":\"a\",\"source\":\"s\",\"tokens\":400,\"score\":10}]}"))
            self.assertFalse(result.is_error)
            data=result.structured_content
            self.assertIsInstance(data,dict)
            self.assertIn("a",str(data))
    async def test_unknown_tool(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("not_a_registered_tool",{})
            self.assertTrue(result.is_error)
    async def test_invalid_arguments(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("fuse_rankings",json.loads("{\"rankings\":[{\"id\":\"a\",\"documents\":[\"x\",\"x\"]}]}"))
            self.assertTrue(result.is_error)
