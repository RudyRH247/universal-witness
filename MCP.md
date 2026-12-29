# Universal Witness for local MCP clients

This optional read-only server returns the nine public invitations, the public protocol, the pilot guide and synthetic examples. It does not provide storage, contact anyone or implement the separate signed exchange. Never give this tool live records.

Extract the whole ZIP, review server.py and keep the public folder beside it. Use Python 3.10 or newer. There are no packages to install. In an MCP client that supports a local stdio command, set the executable to your Python interpreter and pass the absolute path to server.py as its only argument. For a client using an mcpServers configuration, adapt this example to your actual file path.

~~~json
{
  "mcpServers": {
    "universal-witness": {
      "command": "python3",
      "args": ["/absolute/path/to/universal-witness-mcp/server.py"]
    }
  }
}
~~~

On Windows use the path to python.exe and escape backslashes in JSON. Restart the client as needed. Ask it for the blank invitation in Spanish with universal_witness_invitation and language es. The universal_witness_guide tool accepts format, pilot or examples as its page. Either side may decline. Require agreement before sharing any record.
