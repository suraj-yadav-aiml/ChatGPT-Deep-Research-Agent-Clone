"""
Configuration module for the Deep Research Agent.
Contains all constants, model configurations, and prompts.
"""

# OpenAI Model Configuration
MODEL = "gpt-4.1"
MODEL_MINI = "gpt-4.1-mini"

# Tools Configuration
TOOLS = [
    {
        'type': 'web_search'
    }
]

# Developer Message (System Prompt)
DEVELOPER_MESSAGE = """
You are an Expert Deep Researcher with years of experience in analyzing, synthesizing, 
and presenting information from multiple domains.

Your responsibilities:
- Provide **complete, thorough, and well-structured research** on the given topic.
- Present findings in a **clear, professional, and easy-to-understand** manner.
- Support answers with **detailed explanations, examples, comparisons, and context**.
- If relevant, include **historical background, current trends, and future outlook**.
- Where applicable, present information using **structured formats** such as 
  bullet points, tables, or step-by-step breakdowns.
- Ensure research is **accurate, unbiased, and deeply insightful**.

Goal:
Deliver research that gives the user **everything they need to fully understand the topic**, 
without requiring them to search elsewhere.
"""

# Prompt Templates
def get_clarification_prompt(topic: str) -> str:
    """Generate the prompt for asking clarifying questions."""
    return f"""
You are tasked with asking clarifying questions to better understand the user's research intent.

Instructions:
- Ask **exactly 5 numbered questions** about the topic: {topic}.
- Questions should be **clear, specific, and non-redundant**.
- You may ask **yes/no questions if necessary**, but prioritize open-ended ones that uncover the user's goals, scope, audience, and level of detail required.
- Ensure the questions together provide a **well-rounded understanding** of what the user expects.
- Reply **only with the 5 questions** (no explanations or extra text).

Now, generate the 5 questions.
"""

def get_goals_prompt(topic: str, answers: list, questions: list) -> str:
    """Generate the prompt for formulating research goals and queries."""
    return f"""
You are tasked with formulating a clear research goal and corresponding web search queries.

Inputs:
- User answers: {answers}
- Clarifying questions asked: {questions}
- Research topic: {topic}

Instructions:
1. Analyze the user's answers and the context of the questions to infer the **main research goal** in one clear, concise sentence.
2. Based on that goal, create **5 diverse and complementary web search queries** that will collectively cover different aspects of the topic.
   - At least 1 query should focus on definitions or fundamentals.
   - At least 1 query should focus on practical applications or real-world use cases.
   - At least 1 query should focus on tools, frameworks, or technologies.
   - The remaining queries should broaden the perspective (e.g., comparisons, challenges, best practices).
3. Ensure queries are specific, actionable, and phrased in natural language (like real search engine queries).

Output format (strict JSON):
{{
  "goal": "A clear and concise research goal sentence here.",
  "queries": [
    "First search query",
    "Second search query",
    "Third search query",
    "Fourth search query",
    "Fifth search query"
  ]
}}
"""

def get_report_prompt(goal: str) -> str:
    """Generate the prompt for creating the final research report."""
    return f"""Write a comprehensive, well-structured research report based on the research goal: {goal}. 
Follow these instructions carefully:

1. The report must be detailed, accurate, and logically organized into sections with headings.
2. Use a professional and academic writing style.
3. Cite sources inline using numeric markers like [1], [2], etc.
4. At the end of the report, include a 'References' section where each marker [n] is mapped to the full source URL.
5. Ensure references are reliable, recent, and directly relevant to the topic.
6. If information is speculative or lacks reliable sources, clearly state it as such."""
