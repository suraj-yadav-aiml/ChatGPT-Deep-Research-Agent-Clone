"""
Streamlit UI module for the Deep Research Agent.
Provides a user-friendly web interface for conducting research.
"""

import streamlit as st
import time
import traceback
from typing import List, Dict, Any
from research_agent import ResearchAgent


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if 'api_key' not in st.session_state:
        st.session_state.api_key = ''
    
    if 'research_agent' not in st.session_state:
        st.session_state.research_agent = None
    
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 'api_setup'
    
    if 'topic' not in st.session_state:
        st.session_state.topic = ''
    
    if 'questions' not in st.session_state:
        st.session_state.questions = []
    
    if 'answers' not in st.session_state:
        st.session_state.answers = []
    
    if 'research_results' not in st.session_state:
        st.session_state.research_results = None
    
    if 'is_processing' not in st.session_state:
        st.session_state.is_processing = False


def display_header():
    """Display the main header and description."""
    st.title("🔍 Deep Research Agent")
    st.markdown("""
    **Your AI-powered research assistant that conducts comprehensive, in-depth research on any topic.**
    
    This tool will:
    1. Ask clarifying questions to understand your research needs
    2. Generate targeted search queries
    3. Conduct web research with multiple iterations
    4. Provide a comprehensive, well-structured research report
    
    ---
    """)

def api_setup_section():
    """Handle API key setup section."""
    st.header("🔑 Step 1: Enter Your OpenAI API Key")
    
    st.markdown("""
    **Important:** You need your own OpenAI API key to use this tool. 
    - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
    - Your API key is stored only in your browser session and is never saved
    - You will be charged for your own API usage
    """)
    
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        help="Enter your OpenAI API key (starts with 'sk-')"
    )
    
    if st.button("Set API Key", type="primary"):
        if api_key.strip() and api_key.startswith("sk-"):
            st.session_state.api_key = api_key.strip()
            try:
                # Test the API key by creating a research agent
                st.session_state.research_agent = ResearchAgent(api_key=api_key.strip())
                st.session_state.current_step = 'topic_input'
                st.rerun()
            except Exception as e:
                st.error(f"Invalid API key or connection error: {str(e)}")
                st.error(f"Traceback: {traceback.format_exc()}")
                st.session_state.api_key = ''
        else:
            st.error("Please enter a valid OpenAI API key (should start with 'sk-')")


def topic_input_section():
    """Handle topic input section."""
    st.header("📝 Step 2: Enter Your Research Topic")
    
    topic = st.text_input(
        "What would you like to research?",
        placeholder="e.g., 'What is context engineering in AI?'",
        help="Enter a clear, specific research topic"
    )
    
    if st.button("Start Research", type="primary"):
        if topic.strip():
            st.session_state.topic = topic.strip()
            st.session_state.current_step = 'generating_questions'
            st.rerun()
        else:
            st.error("Please enter a research topic.")


def generating_questions_section():
    """Handle the question generation section."""
    st.header("🤔 Step 3: Generating Clarifying Questions")
    
    with st.spinner("Generating clarifying questions..."):
        try:
            questions = st.session_state.research_agent.generate_clarifying_questions(
                st.session_state.topic
            )
            st.session_state.questions = questions
            st.session_state.current_step = 'answering_questions'
            st.rerun()
        except Exception as e:
            st.error(f"Error generating questions: {str(e)}")
            st.error(f"Traceback: {traceback.format_exc()}")
            st.session_state.current_step = 'topic_input'


def answering_questions_section():
    """Handle the question answering section."""
    st.header("💬 Step 4: Answer Clarifying Questions")
    st.markdown(f"**Research Topic:** {st.session_state.topic}")
    
    st.markdown("""
    To provide you with the most relevant research, please answer these questions:
    """)
    
    answers = []
    questions = st.session_state.questions
    
    for i, question in enumerate(questions):
        if i < len(st.session_state.answers):
            # Show previous answers
            st.markdown(f"**Q{i+1}:** {question}")
            st.info(f"**Your Answer:** {st.session_state.answers[i]}")
        else:
            # Get new answer
            answer = st.text_area(
                f"Q{i+1}: {question}",
                key=f"answer_{i}",
                placeholder="Type your answer here...",
                height=100
            )
            if answer.strip():
                answers.append(answer.strip())
    
    # Show all questions and answers
    if len(st.session_state.answers) == len(questions):
        st.success("✅ All questions answered!")
        
        if st.button("Start Research Process", type="primary"):
            st.session_state.current_step = 'conducting_research'
            st.rerun()
    
    # Handle partial answers
    elif answers:
        if st.button("Save Answers", type="secondary"):
            st.session_state.answers.extend(answers)
            st.rerun()


def conducting_research_section():
    """Handle the research conduction section."""
    st.header("🔬 Step 5: Conducting Research")
    st.markdown(f"**Research Topic:** {st.session_state.topic}")
    
    # Create progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        st.session_state.is_processing = True
        
        # Step 1: Generate research plan
        status_text.text("Generating research plan...")
        progress_bar.progress(20)
        
        plan = st.session_state.research_agent.generate_research_plan(
            st.session_state.topic,
            st.session_state.answers,
            st.session_state.questions
        )
        
        # Display the plan
        with st.expander("📋 Research Plan", expanded=True):
            st.markdown(f"**Research Goal:** {plan['goal']}")
            st.markdown("**Search Queries:**")
            for i, query in enumerate(plan['queries'], 1):
                st.markdown(f"{i}. {query}")
        
        # Step 2: Conduct research
        status_text.text("Conducting web research...")
        progress_bar.progress(40)
        
        # Create a placeholder for research progress
        research_progress = st.empty()
        
        # Conduct the research
        research_results = st.session_state.research_agent.conduct_research(
            st.session_state.topic,
            st.session_state.answers,
            st.session_state.questions
        )
        
        progress_bar.progress(100)
        status_text.text("Research completed!")
        
        st.session_state.research_results = research_results
        st.session_state.current_step = 'display_results'
        st.session_state.is_processing = False
        
        st.rerun()
        
    except Exception as e:
        st.error(f"Error during research: {str(e)}")
        st.error(f"Traceback: {traceback.format_exc()}")
        st.session_state.is_processing = False
        st.session_state.current_step = 'topic_input'


def display_results_section():
    """Handle the results display section."""
    st.header("📊 Step 6: Research Results")
    
    if st.session_state.research_results:
        results = st.session_state.research_results
        
        # Display research goal
        st.markdown(f"**Research Goal:** {results['goal']}")
        
        # Display research statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Research Sources", len(results['collected_research']))
        with col2:
            st.metric("Search Queries", len(set(r['query'] for r in results['collected_research'])))
        with col3:
            st.metric("Status", "✅ Complete")
        
        # Display final report
        st.subheader("📄 Final Research Report")
        st.markdown(results['final_report'])
        
        # Download options
        st.subheader("💾 Download Options")
        
        # Download as text
        st.download_button(
            label="Download Report as Text",
            data=results['final_report'],
            file_name=f"research_report_{st.session_state.topic.replace(' ', '_')}.txt",
            mime="text/plain"
        )
        
        # Download as markdown
        st.download_button(
            label="Download Report as Markdown",
            data=results['final_report'],
            file_name=f"research_report_{st.session_state.topic.replace(' ', '_')}.md",
            mime="text/markdown"
        )
        
        # Start new research button
        if st.button("Start New Research", type="primary"):
            # Reset session state
            st.session_state.current_step = 'topic_input'
            st.session_state.topic = ''
            st.session_state.questions = []
            st.session_state.answers = []
            st.session_state.research_results = None
            st.rerun()


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Deep Research Agent",
        page_icon="🔍",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Display header
    display_header()
    
    # Handle different steps
    if st.session_state.current_step == 'api_setup':
        api_setup_section()
    
    elif st.session_state.current_step == 'topic_input':
        topic_input_section()
    
    elif st.session_state.current_step == 'generating_questions':
        generating_questions_section()
    
    elif st.session_state.current_step == 'answering_questions':
        answering_questions_section()
    
    elif st.session_state.current_step == 'conducting_research':
        conducting_research_section()
    
    elif st.session_state.current_step == 'display_results':
        display_results_section()
    
    # Sidebar with information and API key management
    with st.sidebar:
        st.header("🔑 API Key Management")
        
        if st.session_state.api_key:
            st.success("✅ API Key is set")
            if st.button("Change API Key"):
                st.session_state.clear()
                st.rerun()
        else:
            st.warning("⚠️ API Key not set")
        
        st.header("ℹ️ About")
        st.markdown("""
        **Deep Research Agent** uses advanced AI to conduct comprehensive research on any topic.
        
        **Features:**
        - 🤖 AI-powered question generation
        - 🔍 Multi-iteration web research
        - 📊 Comprehensive reporting
        - 📱 User-friendly interface
        
        **How it works:**
        1. Set your OpenAI API key
        2. Enter your research topic
        3. Answer clarifying questions
        4. Let AI conduct research
        5. Get detailed report
        
        **Cost:** You pay for your own API usage
        """)
        
        st.header("⚙️ Settings")
        st.info("All settings are optimized for best results.")
        
        if st.button("Reset Session"):
            st.session_state.clear()
            st.rerun()


if __name__ == "__main__":
    main()
