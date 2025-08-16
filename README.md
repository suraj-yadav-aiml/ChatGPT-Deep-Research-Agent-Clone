# ChatGPT Deep Research Agent Clone

## 🤖 What is ChatGPT Deep Research Agent Clone?

The **ChatGPT Deep Research Agent Clone** is an AI-powered research assistant that conducts comprehensive, in-depth research on any topic using OpenAI's API and web search capabilities. This is a modular, web-based implementation of a deep research system that mimics the functionality of advanced AI research tools.

### 🎯 Key Features

- **🤖 AI-Powered Question Generation**: Automatically generates clarifying questions to understand your research needs
- **🔍 Multi-Iteration Web Research**: Conducts comprehensive web searches with multiple iterations until research goals are met
- **📊 Comprehensive Reporting**: Generates detailed, well-structured research reports
- **📱 User-Friendly Interface**: Clean Streamlit web interface for easy interaction
- **💾 Download Options**: Export research reports in multiple formats (TXT, MD)
- **🔑 Secure API Management**: Users provide their own OpenAI API keys for cost control
- **🛡️ Comprehensive Error Handling**: Detailed traceback information for debugging

###  Architecture

The application is built with a modular architecture:

```
ChatGPT-Deep-Research-Agent/
├── app.py                 # Main Streamlit application entry point
├── streamlit_ui.py        # Streamlit UI components and interface
├── research_agent.py      # Core research functionality
├── config.py             # Configuration and prompt templates
├── deep-research-agent.py # Original command-line version
├── run_app.py            # Launcher script with error checking
├── test_modules.py       # Test script to verify setup
├── requirements.txt      # Python dependencies
├── pyproject.toml        # Project configuration (uv)
├── uv.lock              # Locked dependencies (uv)
└── README.md            # This file
```

## 🚀 How to Use ChatGPT Deep Research Agent Clone

### Step-by-Step Usage Guide

#### **Step 1: API Key Setup**
1. Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Launch the application (see installation instructions below)
3. Enter your API key in the "Step 1: Enter Your OpenAI API Key" section
4. Click "Set API Key" to validate and proceed

#### **Step 2: Research Topic Input**
1. In "Step 2: Enter Your Research Topic", type your research question
2. Be specific and clear about what you want to research
3. Examples:
   - "What is context engineering in AI?"
   - "How do quantum computers work?"
   - "What are the latest developments in renewable energy?"
4. Click "Start Research" to proceed

#### **Step 3: Answer Clarifying Questions**
1. The AI will generate 5 clarifying questions to better understand your needs
2. Answer each question thoughtfully to provide context
3. Your answers help the AI create more targeted research queries
4. Click "Save Answers" after answering each question
5. Once all questions are answered, click "Start Research Process"

#### **Step 4: Research Execution**
1. The AI will generate a research plan with specific search queries
2. Watch the progress as the system conducts web research
3. The research may involve multiple iterations to ensure completeness
4. The system evaluates research quality and generates additional queries if needed

#### **Step 5: Review Results**
1. View the comprehensive research report
2. Check research statistics (sources, queries, status)
3. Download the report in your preferred format:
   - **Text format** (.txt) for simple text editors
   - **Markdown format** (.md) for rich formatting
4. Start a new research project or modify your current one

### 🔄 Research Process Flow

```
User Input → AI Questions → User Answers → Research Plan → 
Web Searches → Evaluation → Additional Searches (if needed) → 
Final Report → Download Options
```

## 📦 Installation Guide

### Prerequisites

- **Python 3.12 or higher**
- **uv package manager** (recommended) or pip
- **OpenAI API key**
- **Internet connection**

### Option 1: Using uv Package Manager (Recommended)

#### **Step 1: Clone the Repository**
```bash
git clone https://github.com/yourusername/ChatGPT-Deep-Research-Agent.git
cd ChatGPT-Deep-Research-Agent
```

#### **Step 2: Install Dependencies with uv**
```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Sync dependencies (this will install all packages listed in pyproject.toml)
uv sync
```

#### **Step 3: Verify Installation**
```bash
# Run the test script to verify everything is working
python test_modules.py
```

You should see output like:
```
🧪 Deep Research Agent - Module Test
========================================
🔍 Testing module imports...
✅ config.py imported successfully
✅ research_agent.py imported successfully
✅ streamlit_ui.py imported successfully
✅ app.py imported successfully

🔧 Testing configuration...
✅ Configuration test passed

🤖 Testing ResearchAgent...
✅ ResearchAgent test passed

🌍 Testing environment...
ℹ️  No .env file found (this is fine - users can input API key in the UI)

========================================
📊 Test Results: 4/4 tests passed
🎉 All tests passed! The application is ready to run.
```

#### **Step 4: Launch the Application**
```bash
# Option A: Using the launcher script (recommended)
python run_app.py

# Option B: Direct Streamlit command
uv run streamlit run app.py
```

### Option 2: Using pip (Alternative)

If you prefer pip over uv:

```bash
# Clone the repository
git clone https://github.com/yourusername/ChatGPT-Deep-Research-Agent.git
cd ChatGPT-Deep-Research-Agent

# Install dependencies
pip install -r requirements.txt

# Run tests
python test_modules.py

# Launch the application
python run_app.py
```

## 🌐 Accessing the Application

Once launched, the application will be available at:
- **Local URL**: http://localhost:8501
- **Network URL**: http://your-ip-address:8501 (for access from other devices)

## 🔧 Configuration

### Environment Variables (Optional)

You can create a `.env` file in the project root for optional configuration:

```bash
# .env file
OPENAI_API_KEY=your_openai_api_key_here
```

**Note**: The app allows users to input their API key directly in the interface, so this step is optional.

### Model Configuration

The application uses the following models (configured in `config.py`):

- **Primary Model**: `gpt-4.1` for research and report generation
- **Secondary Model**: `gpt-4.1-mini` for question generation
- **Tools**: Web search capabilities for real-time information

## 🛠️ Development

### Project Structure

- **`config.py`**: Contains all configuration constants, model settings, and prompt templates
- **`research_agent.py`**: Core research functionality with the `ResearchAgent` class
- **`streamlit_ui.py`**: Streamlit UI components and user interface logic
- **`app.py`**: Main application entry point
- **`run_app.py`**: Launcher script with dependency and environment checks
- **`test_modules.py`**: Test script to verify all components work correctly

### Running Tests

```bash
# Run the comprehensive test suite
python test_modules.py

# Test specific components
python -c "import config; print('Config OK')"
python -c "import research_agent; print('Research Agent OK')"
python -c "import streamlit_ui; print('UI OK')"
```

### Debugging

The application includes comprehensive error handling with detailed traceback information:

- **Console Logging**: All errors are logged to the console with full traceback
- **UI Error Display**: Errors are shown in the Streamlit interface with traceback
- **Test Script**: Use `python test_modules.py` to verify setup

## 💰 Cost Management

**Important**: You are responsible for your own API usage costs:

- The app stores your API key only in your browser session
- API keys are never saved permanently on the server
- Each research session may involve multiple API calls
- Monitor your usage at [OpenAI Platform](https://platform.openai.com/usage)



##  Support

### Common Issues

1. **"Module not found" errors**
   - Run `uv sync` to install dependencies
   - Verify Python version is 3.12+

2. **"Invalid API key" errors**
   - Check your API key at [OpenAI Platform](https://platform.openai.com/api-keys)
   - Ensure the key starts with "sk-"

3. **"Port 8501 already in use"**
   - Stop other Streamlit applications
   - Or change the port in `run_app.py`


## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for the web interface
- Powered by [OpenAI API](https://openai.com/api/) for AI capabilities
- Managed with [uv](https://github.com/astral-sh/uv) for fast Python package management

---

**Happy Researching! 🔍📚**
