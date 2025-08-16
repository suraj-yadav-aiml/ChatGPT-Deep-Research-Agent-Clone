
from openai import OpenAI
import os, json, itertools
from IPython.display import display, Markdown
from dotenv import load_dotenv,find_dotenv


client = OpenAI()

MODEL = "gpt-4.1"
MODEL_MINI = "gpt-4.1-mini"
TOOLS = [
    {
        'type': 'web_search'
    }
]


developer_message = """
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



# Request the topic of research
topic = input("Please enter the research topic : ")

# ## 2. LLM ask questions

# Define here the prompt to clarify

prompt_to_clarify = f"""
You are tasked with asking clarifying questions to better understand the user's research intent.

Instructions:
- Ask **exactly 5 numbered questions** about the topic: {topic}.
- Questions should be **clear, specific, and non-redundant**.
- You may ask **yes/no questions if necessary**, but prioritize open-ended ones that uncover the user's goals, scope, audience, and level of detail required.
- Ensure the questions together provide a **well-rounded understanding** of what the user expects.
- Reply **only with the 5 questions** (no explanations or extra text).

Now, generate the 5 questions.
"""

# Get the OpenAI API to ask 5 clarifying questions
clarify = client.responses.create(
    model=MODEL_MINI,
    input=prompt_to_clarify,
    instructions=developer_message  # A system (or developer) message inserted into the model's context.
)



questions = clarify.output[0].content[0].text.split("\n")

# Ask each question to the user
answers = []
for idx, question in enumerate(questions, start=1):
    answer = input(f"Q{idx}: {question}")
    answers.append(answer)

# ## 3. Web Searches
# ### 3.1 Goal and Queries

# Write the prompt_goals prompt
prompt_goals = f"""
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


goal_and_queries = client.responses.create(
    model=MODEL,
    input=prompt_goals,
    instructions=developer_message,
    previous_response_id=clarify.id
)

plan = json.loads(goal_and_queries.output[0].content[0].text)

goal = plan['goal']
queries = plan['queries']

# ### 3.2 Web Search
# Web search with the the responses endpoint

# Build the function for the web searches

def run_search(query: str):
    web_search = client.responses.create(
        model=MODEL,
        input=f"Search: {query}",
        instructions=developer_message,
        tools=TOOLS
    )

    return {
        'query': query,
        'resp_id': web_search.id,
        'research_output': web_search.output[1].content[0].text
    }

# # Verifying if we have enough information to reach the goal
# Create a function that evaluates the outcome

def evaluate(collected: list):
    review = client.responses.create(
        model=MODEL,
        input=[
            {
                "role": "developer",
                "content": (
                    f"Research goal: {goal}\n\n"
                    "You are tasked with evaluating whether the provided research information fully satisfies the research goal. "
                    "Consider coverage, accuracy, and completeness."
                ),
            },
            {
                "role": "assistant",
                "content": json.dumps(collected),
            },
            {
                "role": "user",
                "content": (
                    "Based only on the provided research information, does it fully satisfy the research goal?\n"
                    "Answer strictly with 'Yes' or 'No'. Do not provide explanations."
                ),
            },
        ],
        instructions=developer_message,
    )

    return review.output[0].content[0].text.strip().lower() == "yes"


# Verifying if we have enough info

collected = []

for iteration in itertools.count():
    print(f"\n--- Iteration {iteration + 1} ---")
    
    # Run searches for each query
    for q in queries:
        print(f"  Executing search: '{q}'")
        result = run_search(query=q)
        collected.append(result)
        print(f"  Result: {json.dumps(result, indent=2)[:200]}...")  

    # Evaluate if goal is met
    print(f"  Total collected results: {len(collected)}")
    print("  Evaluating against goal...")
    evaluation = evaluate(collected=collected)
    print(f"  Evaluation result: {evaluation}")

    if evaluation:
        print("Goal achieved! Exiting loop.")
        break

    # If goal not met, generate new queries
    print("Goal not achieved. Generating new queries...")

    try:
        more_queries = client.responses.create(
            model=MODEL,
            input=[
                {"role": "assistant", "content": f"Current data: {json.dumps(collected)}"},
                {"role": "user", "content": f"This has not met the goal: {goal}. Write 5 other web searches to achieve the goal"}
            ],
            instructions=developer_message,
            previous_response_id=goal_and_queries.id
        )
        print("  Successfully received response from client.")
        
        queries = json.loads(more_queries.output[0].content[0].text)
        
    except Exception as e:
        print(f"Failed to generate new queries: {e}")
        print("Exiting due to error.")
        raise

# ## Write the final report
report = client.responses.create(
    model=MODEL,
    input=[
        {
            "role": "developer",
            "content": (
                f"Write a comprehensive, well-structured research report based on the research goal: {goal}. "
                "Follow these instructions carefully:\n\n"
                "1. The report must be detailed, accurate, and logically organized into sections with headings.\n"
                "2. Use a professional and academic writing style.\n"
                "3. Cite sources inline using numeric markers like [1], [2], etc.\n"
                "4. At the end of the report, include a 'References' section where each marker [n] is mapped to the full source URL.\n"
                "5. Ensure references are reliable, recent, and directly relevant to the topic.\n"
                "6. If information is speculative or lacks reliable sources, clearly state it as such.\n"
            )
        },
        {
            "role": "assistant",
            "content": json.dumps(collected)
        }
    ],
    instructions=developer_message
)


print("\n=== FINAL REPORT ===")
display(Markdown(report.output[0].content[0].text))

