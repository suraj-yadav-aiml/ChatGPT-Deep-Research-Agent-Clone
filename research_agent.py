"""
Core Research Agent module.
Contains the main functionality for conducting deep research using OpenAI's API.
"""

import json
import itertools
import traceback
from typing import List, Dict, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv, find_dotenv
from config import (
    MODEL, MODEL_MINI, TOOLS, DEVELOPER_MESSAGE,
    get_clarification_prompt, get_goals_prompt, get_report_prompt
)

# Load environment variables
load_dotenv(find_dotenv())


class ResearchAgent:
    """
    Main class for conducting deep research using OpenAI's API.
    """
    
    def __init__(self, api_key: str = None):
        """Initialize the research agent with OpenAI client."""
        if api_key:
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = OpenAI()
        self.clarify_response_id = None
        self.goal_and_queries_response_id = None
        
    def generate_clarifying_questions(self, topic: str) -> List[str]:
        """
        Generate 5 clarifying questions about the research topic.
        
        Args:
            topic (str): The research topic
            
        Returns:
            List[str]: List of 5 clarifying questions
        """
        try:
            prompt = get_clarification_prompt(topic)
            
            clarify = self.client.responses.create(
                model=MODEL_MINI,
                input=prompt,
                instructions=DEVELOPER_MESSAGE
            )
            
            self.clarify_response_id = clarify.id
            questions = clarify.output[0].content[0].text.split("\n")
            return questions
        except Exception as e:
            print(f"Error in generate_clarifying_questions: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def generate_research_plan(self, topic: str, answers: List[str], questions: List[str]) -> Dict[str, Any]:
        """
        Generate research goal and search queries based on user answers.
        
        Args:
            topic (str): The research topic
            answers (List[str]): User answers to clarifying questions
            questions (List[str]): The clarifying questions asked
            
        Returns:
            Dict[str, Any]: Dictionary containing 'goal' and 'queries'
        """
        try:
            prompt = get_goals_prompt(topic, answers, questions)
            
            goal_and_queries = self.client.responses.create(
                model=MODEL,
                input=prompt,
                instructions=DEVELOPER_MESSAGE,
                previous_response_id=self.clarify_response_id
            )
            
            self.goal_and_queries_response_id = goal_and_queries.id
            plan = json.loads(goal_and_queries.output[0].content[0].text)
            return plan
        except Exception as e:
            print(f"Error in generate_research_plan: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def run_search(self, query: str) -> Dict[str, str]:
        """
        Execute a web search for a given query.
        
        Args:
            query (str): The search query
            
        Returns:
            Dict[str, str]: Dictionary containing query, response ID, and research output
        """
        try:
            web_search = self.client.responses.create(
                model=MODEL,
                input=f"Search: {query}",
                instructions=DEVELOPER_MESSAGE,
                tools=TOOLS
            )
            
            return {
                'query': query,
                'resp_id': web_search.id,
                'research_output': web_search.output[1].content[0].text
            }
        except Exception as e:
            print(f"Error in run_search for query '{query}': {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def evaluate_research_completeness(self, collected: List[Dict[str, str]], goal: str) -> bool:
        """
        Evaluate whether the collected research information satisfies the research goal.
        
        Args:
            collected (List[Dict[str, str]]): List of collected research results
            goal (str): The research goal
            
        Returns:
            bool: True if goal is satisfied, False otherwise
        """
        try:
            review = self.client.responses.create(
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
                instructions=DEVELOPER_MESSAGE,
            )
            
            return review.output[0].content[0].text.strip().lower() == "yes"
        except Exception as e:
            print(f"Error in evaluate_research_completeness: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def generate_additional_queries(self, collected: List[Dict[str, str]], goal: str) -> List[str]:
        """
        Generate additional search queries if the current research doesn't satisfy the goal.
        
        Args:
            collected (List[Dict[str, str]]): List of collected research results
            goal (str): The research goal
            
        Returns:
            List[str]: List of new search queries
        """
        try:
            more_queries = self.client.responses.create(
                model=MODEL,
                input=[
                    {"role": "assistant", "content": f"Current data: {json.dumps(collected)}"},
                    {"role": "user", "content": f"This has not met the goal: {goal}. Write 5 other web searches to achieve the goal"}
                ],
                instructions=DEVELOPER_MESSAGE,
                previous_response_id=self.goal_and_queries_response_id
            )
            
            return json.loads(more_queries.output[0].content[0].text)
        except Exception as e:
            print(f"Error in generate_additional_queries: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def conduct_research(self, topic: str, answers: List[str], questions: List[str]) -> Dict[str, Any]:
        """
        Conduct the complete research process.
        
        Args:
            topic (str): The research topic
            answers (List[str]): User answers to clarifying questions
            questions (List[str]): The clarifying questions asked
            
        Returns:
            Dict[str, Any]: Dictionary containing research results and final report
        """
        try:
            # Generate research plan
            plan = self.generate_research_plan(topic, answers, questions)
            goal = plan['goal']
            queries = plan['queries']
            
            # Conduct research iterations
            collected = []
            
            for iteration in itertools.count():
                # Run searches for each query
                for query in queries:
                    result = self.run_search(query=query)
                    collected.append(result)
                
                # Evaluate if goal is met
                evaluation = self.evaluate_research_completeness(collected=collected, goal=goal)
                
                if evaluation:
                    break
                
                # Generate new queries if goal not met
                try:
                    new_queries_response = self.generate_additional_queries(collected, goal)
                    queries = new_queries_response
                except Exception as e:
                    print(f"Failed to generate new queries: {e}")
                    print(f"Traceback: {traceback.format_exc()}")
                    break
            
            # Generate final report
            report = self.generate_final_report(collected, goal)
            
            return {
                'goal': goal,
                'collected_research': collected,
                'final_report': report
            }
        except Exception as e:
            print(f"Error in conduct_research: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
    
    def generate_final_report(self, collected: List[Dict[str, str]], goal: str) -> str:
        """
        Generate the final comprehensive research report.
        
        Args:
            collected (List[Dict[str, str]]): List of collected research results
            goal (str): The research goal
            
        Returns:
            str: The final research report
        """
        try:
            report = self.client.responses.create(
                model=MODEL,
                input=[
                    {
                        "role": "developer",
                        "content": get_report_prompt(goal)
                    },
                    {
                        "role": "assistant",
                        "content": json.dumps(collected)
                    }
                ],
                instructions=DEVELOPER_MESSAGE
            )
            
            return report.output[0].content[0].text
        except Exception as e:
            print(f"Error in generate_final_report: {str(e)}")
            print(f"Traceback: {traceback.format_exc()}")
            raise
