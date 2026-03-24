# LearnLoop Research Synthesis Agent

A multi-step research agent built with **Claude Desktop + MCP** for the HBS LTV Spring 2026 AI Build Exercise.

## What This Agent Does

This agent connects Claude Desktop to a local folder of research documents (interview notes, competitor analyses, meeting transcripts, financial models) and gives Claude tools to:

- **Read and search** every document in the folder
- **Synthesize across sources** — not just summarize one file, but pull themes across all of them
- **Save structured reports** that update as new documents are added
- **Track action items and risks** found across documents

This is a genuine multi-step workflow with conditional logic: Claude reads what's available, decides which documents are most relevant to the task, and produces different outputs depending on what it finds.

---

## Project Structure

```
LTV/
├── mcp_server/
│   ├── research_agent_server.py   # Custom MCP server (the core of this project)
│   └── requirements.txt
├── sample_documents/              # Drop your research files here
│   ├── market_research_notes.txt
│   ├── competitor_analysis.txt
│   ├── team_meeting_transcript.txt
│   └── financial_projections.txt
├── reports/                       # Agent saves synthesis reports here
├── claude_desktop_config/
│   └── claude_desktop_config.json # Copy this into Claude Desktop settings
├── example_workflows/
│   └── research_pipeline_prompts.md  # Ready-to-use agent prompts
└── README.md
```

---

## Setup Instructions

### Step 1 — Install Claude Desktop

Download from [claude.ai/download](https://claude.ai/download) and sign in with your Anthropic account.

### Step 2 — Install Python dependencies

```bash
cd mcp_server
pip install -r requirements.txt
```

This installs the `mcp` library that lets our Python script speak the MCP protocol.

### Step 3 — Configure Claude Desktop

1. Open Claude Desktop → **Settings** → **Developer** tab
2. Click **Edit Config** (opens `claude_desktop_config.json`)
3. Replace the contents with the config from `claude_desktop_config/claude_desktop_config.json`
4. **Update the absolute paths** — replace `/ABSOLUTE/PATH/TO/LTV` with the actual path to this folder on your machine

   On Mac/Linux, run `pwd` in this directory to get the path.
   On Windows, right-click the folder → Properties to find the full path.

Example (Mac):
```json
{
  "mcpServers": {
    "research-agent": {
      "command": "python3",
      "args": ["/Users/yourname/LTV/mcp_server/research_agent_server.py"],
      "env": {}
    }
  }
}
```

### Step 4 — Restart Claude Desktop

Quit and reopen Claude Desktop. You should see **research-agent** listed as a connected tool in the interface (look for the tools/plug icon).

### Step 5 — Add your documents

Drop any `.txt`, `.md`, or other text files into `sample_documents/`. The agent can read anything plain-text.

### Step 6 — Run a workflow

Open Claude Desktop and paste any prompt from `example_workflows/research_pipeline_prompts.md`. Claude will call the MCP tools automatically to complete the multi-step task.

---

## MCP Tools Provided

| Tool | What It Does |
|------|-------------|
| `list_documents` | Lists all files in the documents folder with sizes and dates |
| `read_document` | Reads the full content of a specific file |
| `search_documents` | Searches all documents for a keyword or regex pattern |
| `save_report` | Saves a synthesis report to the `reports/` folder |
| `list_reports` | Lists all previously saved reports |
| `read_report` | Reads a previously saved report |
| `get_document_stats` | Returns a summary (file count, total size, file types) |

---

## Example Agent Output

When you run **Workflow 1 (Full Research Synthesis)**, Claude will:

1. Call `list_documents` → sees 4 files
2. Call `get_document_stats` → confirms total size, file types
3. Call `read_document` 4 times → reads each file
4. Synthesize across all sources → produces a structured report
5. Call `save_report` → saves the report to `reports/`

The output is a Markdown report with an executive summary, key findings per section, quoted data points from the source documents, and a list of open questions — all produced in a single conversation turn.

---

## Why This Qualifies as a Strong 2A Build

- **Multi-step pipeline**: Claude takes 5-10 tool calls per workflow, not just one
- **Multiple sources**: synthesizes across 4+ documents, not just one
- **Conditional logic**: Workflow 4 (incremental update) reads the existing report first and decides what's new vs. what contradicts prior findings
- **Custom MCP server**: not a pre-built integration — built from scratch using the MCP Python SDK
- **Practical output**: saves structured reports that update as new documents are added

---

## Adding More Documents

Just drop files into `sample_documents/`. Supported formats:
- `.txt` — plain text
- `.md` — Markdown
- Any other plain-text format (CSV, JSON, etc.)

For PDFs or Word docs, export to `.txt` first, or add a PDF-parsing MCP server alongside this one.

---

## Extending the Agent

The MCP server is a single Python file (`mcp_server/research_agent_server.py`). To add new tools, add a new function decorated with `@mcp.tool()`. For example:

```python
@mcp.tool()
def summarize_document(filename: str, max_sentences: int = 5) -> str:
    """Summarize a document in N sentences."""
    content = read_document(filename)
    # ... call a local summarization model or return content for Claude to summarize
    return content
```

To connect to external APIs (web search, email, calendar), add the relevant MCP server to the Claude Desktop config alongside this one.
