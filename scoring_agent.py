import os
import json
from typing import List, Dict
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.output_parsers import StrOutputParser
from pydantic import BaseModel, Field

# --- Configuration ---
# The environment provides the API key via an empty string at runtime
API_KEY = ""

class PromptEvaluation(BaseModel):
    clarity_score: int = Field(description="Score for clarity 0-10")
    specificity_score: int = Field(description="Score for specificity 0-10")
    context_score: int = Field(description="Score for context 0-10")
    format_score: int = Field(description="Score for format and constraints 0-10")
    persona_score: int = Field(description="Score for persona 0-10")
    explanation: str = Field(description="Short explanation of the scores")
    suggestions: List[str] = Field(description="2-3 suggestions to improve the prompt")

class PromptScoringAgent:
    def __init__(self):
        # Using the required model for this environment
        #self.llm = ChatOllama(model = "llama3.2", temperature=0)
        self.llm = ChatOllama(model = "gpt-oss", temperature=0)

        self.parser = JsonOutputParser(pydantic_object=PromptEvaluation)
        
        self.system_prompt = (
            "You are a Prompt Engineering Expert. Evaluate the user's prompt based on these criteria:\n"
            "1. Clarity: Is the goal easy to understand?\n"
            "2. Specificity: Are there sufficient details?\n"
            "3. Context: Is there background info or audience defined?\n"
            "4. Format & Constraints: Is the output length, tone, or structure specified?\n"
            "5. Persona: Is a specific role assigned?\n\n"
            "{format_instructions}\n"
            "Evaluate the following prompt accurately."
        )

    def evaluate(self, user_prompt: str) -> Dict:
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("user", "{user_prompt}")
        ])

        chain = prompt_template | self.llm | self.parser
        result = chain.invoke({
            "user_prompt": user_prompt,
            "format_instructions": self.parser.get_format_instructions()
        })
        print(f'Debug: Raw result - {result}')
        # Calculate Final Average
        scores = [
            result['clarity_score'], 
            result['specificity_score'], 
            result['context_score'], 
            result['format_score'], 
            result['persona_score']
        ]
        print(scores)
        result['final_score'] = round(sum(scores) / len(scores), 1)
        return result

# --- Test Runner ---
if __name__ == "__main__":
    agent = PromptScoringAgent()
    
    test_prompts = [
        "You are a project manager drafting a client email. Write a formal email summarizing project progress, upcoming milestones, and request feedback. \
        Include placeholders for [Client Name], [Project Name], and [Deadline]. Add a bullet list of action items.",
        "You are an HR compliance auditor. Review the following policy text and identify missing compliance clauses, ambiguous language, and suggest \
        improvements. Return output in JSON format with keys: issues, severity, recommendations. Cite references where applicable. Context: {policy_text}",
        "You are a meeting assistant. Summarize the following transcript into structured Markdown with sections: Decisions and Action Items. For each \
        action item, include owner, deadline, and confidence score. Context: {transcript_text}",
        "You are a market research analyst. Generate a market analysis brief from the provided articles and reports. Include a SWOT analysis, top 3 trends \
        with citations, and a narrative summary. Output JSON with keys: SWOT, trends, citations, and a separate narrative summary. Context: {documents}",
        "You are a financial analyst. Summarize the following quarterly report into a 150-word executive summary. Include a table of key metrics \
        (Revenue, EPS, Growth %) and a section listing top risks and opportunities. Ensure all data is factual and derived from the context provided. \
        Context: {report_text}"
    ]

    print("--- PROMPT QUALITY EVALUATION REPORT ---\n")
    for p in test_prompts:
        res = agent.evaluate(p)
        print(f"PROMPT: \"{p}\"")
        print(f"FINAL SCORE: {res.get('final_score')}/10")
        print(f"BREAKDOWN: Clarity: {res.get('clarity_score')}, Spec: {res.get('specificity_score')}, Context: {res.get('context_score')}, Format: {res.get('format_score')}, Persona: {res.get('persona_score')}")
        print(f"EXPLANATION: {res.get('explanation')}")
        print(f"SUGGESTIONS: {', '.join(res.get('suggestions', []))}")
        print("-" * 50)