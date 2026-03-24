#!/usr/bin/env python3
"""
Research Synthesis MCP Server
-------------------------------
A custom MCP server that gives Claude Desktop the ability to:
  1. Read documents from a local folder
  2. List and search through documents
  3. Save structured synthesis reports
  4. Track research sessions

Use with Claude Desktop by pointing the config at this file.
"""

import json
import os
import re
from datetime import datetime
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# ── Configuration ─────────────────────────────────────────────────────────────

# Resolve paths relative to this file so the server works wherever it lives
SERVER_DIR = Path(__file__).parent.resolve()
PROJECT_ROOT = SERVER_DIR.parent
DOCS_DIR = PROJECT_ROOT / "sample_documents"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Ensure output directory exists at startup
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# ── MCP Server ────────────────────────────────────────────────────────────────

mcp = FastMCP("Research Synthesis Agent")


# ── Tools ─────────────────────────────────────────────────────────────────────

@mcp.tool()
def list_documents(folder: str = "") -> str:
    """
    List all readable documents in the documents folder (or a sub-folder).

    Args:
        folder: Optional sub-folder name inside sample_documents/. Leave
                empty to list the top-level documents directory.

    Returns:
        A formatted list of file names with sizes and last-modified dates.
    """
    target = (DOCS_DIR / folder) if folder else DOCS_DIR
    target = target.resolve()

    # Safety: keep access inside the documents directory
    if not str(target).startswith(str(DOCS_DIR)):
        return "Error: access outside the documents directory is not allowed."

    if not target.exists():
        return f"Folder '{folder}' does not exist inside sample_documents/."

    entries = []
    for path in sorted(target.rglob("*")):
        if path.is_file():
            rel = path.relative_to(DOCS_DIR)
            size_kb = path.stat().st_size / 1024
            mtime = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
            entries.append(f"  {rel}  ({size_kb:.1f} KB, modified {mtime})")

    if not entries:
        return "No documents found."

    return "Documents available:\n" + "\n".join(entries)


@mcp.tool()
def read_document(filename: str) -> str:
    """
    Read the full text content of a document.

    Args:
        filename: File name (or relative path) inside sample_documents/,
                  e.g. "interview_notes.txt" or "transcripts/call1.txt".

    Returns:
        The file contents as a string, or an error message.
    """
    target = (DOCS_DIR / filename).resolve()

    if not str(target).startswith(str(DOCS_DIR)):
        return "Error: access outside the documents directory is not allowed."

    if not target.exists():
        return f"File '{filename}' not found in sample_documents/."

    if not target.is_file():
        return f"'{filename}' is a directory, not a file."

    try:
        return target.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        return f"Error reading file: {exc}"


@mcp.tool()
def search_documents(query: str, case_sensitive: bool = False) -> str:
    """
    Search all documents for lines containing the query string.

    Args:
        query: Text or regex pattern to search for.
        case_sensitive: Whether the search should be case-sensitive (default False).

    Returns:
        Matching lines with file names and line numbers.
    """
    flags = 0 if case_sensitive else re.IGNORECASE
    try:
        pattern = re.compile(query, flags)
    except re.error as exc:
        return f"Invalid regex pattern: {exc}"

    results = []
    for path in sorted(DOCS_DIR.rglob("*")):
        if not path.is_file():
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue

        rel = path.relative_to(DOCS_DIR)
        for i, line in enumerate(lines, 1):
            if pattern.search(line):
                results.append(f"{rel}:{i}: {line.strip()}")

    if not results:
        return f"No matches found for '{query}'."

    return f"Matches for '{query}':\n" + "\n".join(results)


@mcp.tool()
def save_report(title: str, content: str, format: str = "md") -> str:
    """
    Save a structured synthesis report to the reports/ folder.

    Args:
        title: Report title (used to generate the filename).
        content: Full report text (Markdown or plain text).
        format: File extension — "md" for Markdown, "txt" for plain text.

    Returns:
        The path where the report was saved.
    """
    if format not in ("md", "txt"):
        format = "md"

    # Build a safe filename from the title
    safe_title = re.sub(r"[^\w\s-]", "", title).strip().replace(" ", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{safe_title}.{format}"
    output_path = REPORTS_DIR / filename

    output_path.write_text(content, encoding="utf-8")
    return f"Report saved to: {output_path}"


@mcp.tool()
def list_reports() -> str:
    """
    List all previously saved reports.

    Returns:
        A formatted list of report files with dates and sizes.
    """
    reports = sorted(REPORTS_DIR.glob("*"), reverse=True)
    if not reports:
        return "No reports saved yet."

    lines = []
    for r in reports:
        if r.is_file():
            size_kb = r.stat().st_size / 1024
            mtime = datetime.fromtimestamp(r.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
            lines.append(f"  {r.name}  ({size_kb:.1f} KB, {mtime})")

    return "Saved reports:\n" + "\n".join(lines)


@mcp.tool()
def read_report(filename: str) -> str:
    """
    Read a previously saved report.

    Args:
        filename: File name inside the reports/ folder.

    Returns:
        The report contents.
    """
    target = (REPORTS_DIR / filename).resolve()

    if not str(target).startswith(str(REPORTS_DIR)):
        return "Error: access outside the reports directory is not allowed."

    if not target.exists():
        return f"Report '{filename}' not found."

    return target.read_text(encoding="utf-8", errors="replace")


@mcp.tool()
def get_document_stats() -> str:
    """
    Return a summary of the documents folder: file count, total size, file types.

    Returns:
        A short statistics summary string.
    """
    total_files = 0
    total_bytes = 0
    type_counts: dict[str, int] = {}

    for path in DOCS_DIR.rglob("*"):
        if path.is_file():
            total_files += 1
            total_bytes += path.stat().st_size
            ext = path.suffix.lower() or "(no extension)"
            type_counts[ext] = type_counts.get(ext, 0) + 1

    type_summary = ", ".join(
        f"{ext}: {count}" for ext, count in sorted(type_counts.items())
    )
    return (
        f"Documents folder stats:\n"
        f"  Total files : {total_files}\n"
        f"  Total size  : {total_bytes / 1024:.1f} KB\n"
        f"  File types  : {type_summary or 'none'}"
    )


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    mcp.run()
