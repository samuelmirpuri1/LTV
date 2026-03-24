# Example Agent Workflows

These are copy-paste prompts you can use in Claude Desktop once the MCP server is running.
Each prompt triggers a multi-step workflow using the connected tools.

---

## Workflow 1: Full Research Synthesis

Use this to synthesize everything in your documents folder into a structured report.

```
You are a research analyst. Using the research-agent tools:

1. Call list_documents to see what files are available.
2. Call get_document_stats for a quick overview.
3. Read every document using read_document.
4. Synthesize the key findings across all documents into a structured report with these sections:
   - Executive Summary (3-5 bullet points)
   - Key Customer Insights
   - Competitive Landscape
   - Product & Technical Status
   - Financial Outlook
   - Open Questions & Next Steps
5. Save the report using save_report with the title "Full Research Synthesis".

Be specific — quote data points directly from the documents where relevant.
```

---

## Workflow 2: At-Risk Item Tracker

Use this to find unresolved action items and risks across all your documents.

```
Using the research-agent tools:

1. List all documents with list_documents.
2. Search for action items using search_documents with the query "action item|TODO|due:|risk|concern|issue".
3. Read any documents that had matches to get full context.
4. Produce a prioritized list of:
   a. Open action items (who owns them, when due)
   b. Identified risks and concerns
   c. Unresolved questions
5. Save this as a report titled "Open Items and Risk Tracker".
```

---

## Workflow 3: Competitive Intelligence Brief

Focused synthesis of competitive positioning.

```
Using the research-agent tools:

1. Search documents for competitor mentions using search_documents("competitor|pricing|weakness|strength|differentiat").
2. Read the full competitor analysis document.
3. Also check any other documents for competitive context.
4. Write a 1-page competitive intelligence brief covering:
   - Who are the main competitors and their price points
   - Where LearnLoop wins vs. loses
   - The most important gap in the market to emphasize in sales conversations
5. Save with title "Competitive Intelligence Brief".
```

---

## Workflow 4: Incremental Update (New File Added)

When you add a new document to the folder, use this to update your synthesis.

```
A new document has been added to the research folder. Using the research-agent tools:

1. Call list_documents to find the most recently modified file.
2. Read that new file.
3. Read the most recent saved report using list_reports and read_report.
4. Identify:
   a. What new information the new document adds
   b. Whether it contradicts or updates anything in the existing report
   c. New action items or risks introduced
5. Save an updated report titled "Synthesis Update — [today's date]".
```

---

## Workflow 5: Investor Memo Prep

Pulls together a concise investor-ready summary.

```
Using the research-agent tools, read all available documents and draft a 2-page investor memo for LearnLoop covering:

1. The Problem — what pain are we solving and for whom?
2. The Solution — what does LearnLoop do and what makes it different?
3. Traction & Validation — what evidence do we have from customers?
4. The Market — size, growth, and why now?
5. Business Model — pricing and path to profitability
6. The Ask — how much, for what, and what milestones does it unlock?

Use only facts found in the documents. Flag anything that needs more data with [NEEDS VALIDATION].
Save the result as "Investor Memo Draft".
```
