Prompt Quality Scoring Agent

This agent uses LangChain and gpt-oss to evaluate user-provided prompts against five key metrics of prompt engineering.
Run the folllowing command in your terminal to pull the image followed by running the model.
1) ollama pull gpt-oss:20b
2) ollama run gpt-oss

Installation

Install requirements: pip install langchain-core & Langchain_ollama


Logic

The agent utilizes a JsonOutputParser to force the LLM to return a structured response. It calculates a Final Score by averaging:

Clarity: Is the intent obvious?

Specificity: Are there enough details?

Context: Is there background information?

Format & Constraints: Are there rules for the output?

Persona: Does the LLM have a role?

Usage Instructions

Run the scoring_agent.py script. To use the agent programmatically:

Sample Test Prompts and Expected Performance

Prompt with Scores:
1) "You are a project manager drafting a client email. Write a formal email summarizing project progress, upcoming milestones, and request feedback. \
Include placeholders for [Client Name], [Project Name], and [Deadline]. Add a bullet list of action items.",
FINAL SCORE: 7.8/10
BREAKDOWN: Clarity: 9, Spec: 6, Context: 8, Format: 7, Persona: 9


2) "You are an HR compliance auditor. Review the following policy text and identify missing compliance clauses, ambiguous language, and suggest \
improvements. Return output in JSON format with keys: issues, severity, recommendations. Cite references where applicable. Context: {policy_text}"
FINAL SCORE: 7.6/10
BREAKDOWN: Clarity: 8, Spec: 6, Context: 7, Format: 9, Persona: 8

3) "You are a meeting assistant. Summarize the following transcript into structured Markdown with sections: Decisions and Action Items. For each \
action item, include owner, deadline, and confidence score. Context: {transcript_text}"
FINAL SCORE: 7.0/10
BREAKDOWN: Clarity: 8, Spec: 7, Context: 5, Format: 7, Persona: 8

4) "You are a market research analyst. Generate a market analysis brief from the provided articles and reports. Include a SWOT analysis, top 3 trends \
with citations, and a narrative summary. Output JSON with keys: SWOT, trends, citations, and a separate narrative summary. Context: {documents}"
FINAL SCORE: 7.4/10
BREAKDOWN: Clarity: 8, Spec: 7, Context: 5, Format: 9, Persona: 8

5) "You are a financial analyst. Summarize the following quarterly report into a 150-word executive summary. Include a table of key metrics \
(Revenue, EPS, Growth %) and a section listing top risks and opportunities. Ensure all data is factual and derived from the context provided. \
Context: {report_text}"
FINAL SCORE: 9.0/10
BREAKDOWN: Clarity: 9, Spec: 8, Context: 9, Format: 9, Persona: 10

