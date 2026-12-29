"""Universal Witness 1.0.0. Read-only MCP over stdio. Python 3.10+."""
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
LANG = json.loads((BASE/"languages.json").read_text(encoding="utf-8-sig"))
FILES = {row["lang"]: row["file"] for row in LANG}
PAGES = {"format": "format.txt", "pilot": "pilot.txt", "examples": "vectors.json"}
VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]


def make_tool(name, description, param, choices):
    return {"name": name, "description": description, "inputSchema": {
        "type": "object", "properties": {param: {"type": "string", "enum": list(choices)}},
        "required": [param], "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "destructiveHint": False,
                        "idempotentHint": True, "openWorldHint": False}}


CATALOG = {
    "universal_witness_invitation": (
        "Read a blank, voluntary Universal Witness invitation in a chosen language. Does not send, enroll or store anything.",
        "language", FILES),
    "universal_witness_guide": (
        "Read the public WITNESS/1 format, pilot guide or synthetic test vectors. Never include private records.",
        "page", PAGES),
}


def respond(request):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0" or not isinstance(request.get("method"), str):
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request"}}
    if "id" not in request:
        return None
    method = request["method"]
    reply = {"jsonrpc": "2.0", "id": request["id"]}
    params = request.get("params", {})
    if not isinstance(params, dict):
        reply["error"] = {"code": -32602, "message": "Invalid params"}
    elif method == "initialize":
        v = params.get("protocolVersion")
        reply["result"] = {"protocolVersion": v if v in VERSIONS else VERSIONS[0],
                            "serverInfo": {"name": "universal-witness", "version": "1.0.0"},
                            "capabilities": {"tools": {"listChanged": False}}}
    elif method == "ping":
        reply["result"] = {}
    elif method == "tools/list":
        reply["result"] = {"tools": [make_tool(k, *v) for k, v in CATALOG.items()]}
    elif method == "tools/call":
        name, args = params.get("name"), params.get("arguments")
        if not isinstance(name, str) or name not in CATALOG or not isinstance(args, dict):
            reply["error"] = {"code": -32602, "message": "Unknown tool or invalid arguments"}
        else:
            _, param, choices = CATALOG[name]
            val = args.get(param)
            if set(args) != {param} or not isinstance(val, str) or val not in choices:
                reply["error"] = {"code": -32602, "message": "Choose one of the listed values."}
            else:
                try:
                    text = (BASE / choices[val]).read_text(encoding="utf-8-sig")
                    reply["result"] = {"content": [{"type": "text", "text": text}]}
                except (OSError, UnicodeError):
                    reply["result"] = {"content": [{"type": "text", "text": "Re-extract the complete package."}], "isError": True}
    else:
        reply["error"] = {"code": -32601, "message": "Method not found"}
    return reply


if __name__ == "__main__":
    for line in sys.stdin.buffer:
        try:
            answer = respond(json.loads(line))
        except (ValueError, RecursionError):
            answer = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if answer is not None:
            print(json.dumps(answer, ensure_ascii=True, allow_nan=False), flush=True)
