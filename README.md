# AI Software Developer Agent

A powerful multi-agent system powered by LangGraph and Groq that automatically plans, architects, and codes complete software projects from natural language descriptions. Simply describe what you want to build, and watch as the AI agents collaborate to generate working code.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Architecture](#architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Model Selection](#model-selection)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## Features

- **Multi-Agent Architecture**: Three specialized AI agents work together to deliver complete projects
  - **Planner Agent**: Analyzes requirements and creates comprehensive project plans
  - **Architect Agent**: Breaks down plans into detailed implementation tasks
  - **Coder Agent**: Writes production-ready code using ReAct pattern with file system tools

- **Intelligent Code Generation**: Uses advanced LLMs to generate clean, well-structured code
- **File System Integration**: Automatically creates project directories and manages files
- **Iterative Development**: Processes tasks sequentially, maintaining context across files
- **Safety Features**: Sandboxed file operations within project root directory
- **Flexible Tech Stack**: Supports multiple programming languages and frameworks

## How It Works

The AI Software Developer follows a three-stage workflow:

1. **Planning Phase**
   - User provides a natural language description of the desired software
   - Planner Agent analyzes the request and creates a structured plan including:
     - Project name and description
     - Recommended tech stack
     - List of features to implement
     - Required files with their purposes

2. **Architecture Phase**
   - Architect Agent receives the plan and breaks it down into specific implementation tasks
   - Each task includes:
     - Target file path
     - Detailed implementation instructions
     - Dependencies and integration points
     - Expected functions, classes, and variables

3. **Coding Phase**
   - Coder Agent iterates through each task sequentially
   - For each task, it:
     - Reads existing files to maintain compatibility
     - Generates complete file content (not snippets)
     - Writes the file to the project directory
     - Moves to the next task
   - All generated code appears in the `generated_project/` directory

## Architecture

\`\`\`
┌─────────────────┐
│  User Prompt    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Planner Agent   │ ──► Creates project plan with tech stack and files
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Architect Agent │ ──► Breaks plan into implementation tasks
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Coder Agent    │ ──► Writes code iteratively using ReAct pattern
│  (ReAct Loop)   │     with file system tools
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Generated Code  │ ──► Complete project in generated_project/
└─────────────────┘
\`\`\`

### State Management

The system uses Pydantic models for type-safe state management:

- **Plan**: Contains project metadata, tech stack, features, and file list
- **TaskPlan**: List of implementation tasks with dependencies
- **CoderState**: Tracks current task progress and file content
- **ImplementationTask**: Individual task with file path and description

### Tools Available to Coder Agent

- `write_file(path, content)`: Write complete file content
- `read_file(path)`: Read existing file content
- `list_files(directory)`: List all files in a directory
- `get_current_directory()`: Get the project root path
- `run_cmd(cmd, cwd, timeout)`: Execute shell commands (optional)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Groq API key (free at [console.groq.com](https://console.groq.com))

### Steps

1. **Clone or download this repository**

\`\`\`bash
git clone <your-repo-url>
cd ai-software-developer
\`\`\`

2. **Install dependencies**

\`\`\`bash
pip install -r requirements.txt
\`\`\`

3. **Set up environment variables**

Create a `.env` file in the project root:

\`\`\`bash
cp .env.example .env
\`\`\`

Edit `.env` and add your Groq API key:

\`\`\`
GROQ_API_KEY=your_groq_api_key_here
\`\`\`

## Configuration

### Model Selection

The default model is `llama-3.3-70b-versatile`, which provides excellent code generation capabilities. You can change the model in `agent/graph.py`:

\`\`\`python
llm = ChatGroq(model="llama-3.3-70b-versatile")
\`\`\`

### Recommended Free Models from Groq

| Model | Parameters | Best For | Context Window |
|-------|-----------|----------|----------------|
| `llama-3.3-70b-versatile` | 70B | Complex projects, best quality | 128K tokens |
| `llama-3.1-70b-versatile` | 70B | Alternative 70B option | 128K tokens |
| `mixtral-8x7b-32768` | 8x7B | Fast generation, good quality | 32K tokens |
| `llama-3.1-8b-instant` | 8B | Simple projects, fastest | 128K tokens |

**Recommendation**: Use `llama-3.3-70b-versatile` for best results. The 70B models produce significantly better code quality than 8B models.

### Adjusting Recursion Limit

For complex projects with many files, you may need to increase the recursion limit:

\`\`\`bash
python main.py --recursion-limit 150
\`\`\`

Or programmatically:

\`\`\`python
result = agent.invoke(
    {"user_prompt": "Your prompt here"},
    {"recursion_limit": 150}  # Increase if needed
)
\`\`\`

### Verbose Logging

Enable or disable detailed logging in `agent/graph.py`:

\`\`\`python
set_verbose(True)   # Show detailed execution logs
set_debug(True)     # Show debug information
\`\`\`

## Usage

### Basic Usage

Run the agent from the command line:

\`\`\`bash
python main.py
\`\`\`

You'll be prompted to enter your project description:

\`\`\`
📝 Enter your project prompt: Build a todo list app with Python Flask
\`\`\`

The agent will then:
1. Create a project plan
2. Break it into implementation tasks
3. Generate all the code files
4. Save everything to `generated_project/`

### Custom Recursion Limit

For larger projects:

\`\`\`bash
python main.py --recursion-limit 150
\`\`\`

### Programmatic Usage

Import and use the agent in your own scripts:

\`\`\`python
from agent.graph import agent

result = agent.invoke({
    "user_prompt": "Create a REST API for a blog with user authentication"
})

# Access the generated plan
plan = result["plan"]
print(f"Project: {plan.name}")
print(f"Tech Stack: {plan.techstack}")

# Access the task plan
task_plan = result["task_plan"]
print(f"Total tasks: {len(task_plan.implementation_steps)}")
\`\`\`

### Running the Example

The `agent/graph.py` file includes a built-in example at the bottom:

\`\`\`bash
cd agent
python graph.py
\`\`\`

This will generate a simple calculator web application.

## Project Structure

\`\`\`
ai-software-developer/
├── main.py                    # CLI entry point for the application
├── agent/                     # Main agent package
│   ├── __init__.py           # Package initialization
│   ├── graph.py              # LangGraph workflow and agent definitions
│   ├── states.py             # Pydantic models for state management
│   ├── tools.py              # File system tools for the coder agent
│   └── prompts.py            # Prompt templates for each agent
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create from .env.example)
├── .env.example              # Example environment configuration
├── README.md                 # This file
└── generated_project/        # Output directory for generated code
    └── (your projects appear here)
\`\`\`

## Examples

### Example 1: Simple Web Calculator

\`\`\`bash
python main.py
# Enter: Build a simple calculator web application using HTML and CSS
\`\`\`

**Output**: HTML file with calculator UI and CSS styling

### Example 2: Python CLI Tool

\`\`\`bash
python main.py
# Enter: Create a Python command-line tool that converts CSV to JSON
\`\`\`

**Output**: Python script with CSV parsing and JSON conversion

### Example 3: Flask Web App

\`\`\`bash
python main.py
# Enter: Build a Flask web app with user registration and login
\`\`\`

**Output**: Flask application with routes, templates, and authentication logic

### Example 4: React Component

\`\`\`bash
python main.py
# Enter: Create a React dashboard with charts and data tables
\`\`\`

**Output**: React components with JSX and styling

## Troubleshooting

### Common Issues

**Issue**: `GROQ_API_KEY not found`
- **Solution**: Make sure you created a `.env` file with your API key

**Issue**: `ModuleNotFoundError: No module named 'agent'`
- **Solution**: Make sure you're running `python main.py` from the project root directory, not from inside the `agent/` folder

**Issue**: Agent generates incomplete code
- **Solution**: Try using a larger model like `llama-3.3-70b-versatile` instead of 8B models

**Issue**: `RecursionError` or hits recursion limit
- **Solution**: Increase the recursion limit: `python main.py --recursion-limit 150`

**Issue**: Files not being created
- **Solution**: Check that `generated_project/` directory exists and has write permissions

**Issue**: Code quality is poor
- **Solution**: 
  - Use a more powerful model (70B instead of 8B)
  - Make your prompt more specific and detailed
  - Break complex projects into smaller requests

**Issue**: Agent gets stuck in a loop
- **Solution**: 
  - Check the logs for errors in file operations
  - Simplify your prompt
  - Restart with a fresh `generated_project/` directory

### Debug Mode

Enable verbose logging to see what's happening in `agent/graph.py`:

\`\`\`python
from langchain.globals import set_verbose, set_debug

set_verbose(True)
set_debug(True)
\`\`\`

### Checking Generated Files

After running the agent, check the output:

\`\`\`bash
ls -la generated_project/
cat generated_project/your_file.py
\`\`\`

## Tips for Best Results

1. **Be Specific**: Provide clear, detailed descriptions of what you want
   - Good: "Build a Flask REST API with user authentication, CRUD operations for blog posts, and SQLite database"
   - Bad: "Make a website"

2. **Specify Tech Stack**: Mention the technologies you want to use
   - "using Python and Flask"
   - "with React and Tailwind CSS"
   - "in vanilla JavaScript"

3. **Start Simple**: Begin with smaller projects to understand how the system works

4. **Use Powerful Models**: The 70B models produce significantly better code than 8B models

5. **Iterate**: You can run the agent multiple times with refined prompts

6. **Review Generated Code**: Always review and test the generated code before using in production

## Contributing

Contributions are welcome! Areas for improvement:

- Add support for more LLM providers
- Implement code testing and validation
- Add support for existing project modification
- Create a web UI for easier interaction
- Add support for multi-file refactoring
- Implement code review and optimization agents

## License

MIT License - feel free to use this project for any purpose.

## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph) for agent orchestration
- Powered by [Groq](https://groq.com) for fast LLM inference
- Uses [LangChain](https://github.com/langchain-ai/langchain) for LLM tooling

---

**Happy Coding!** If you encounter any issues or have suggestions, please open an issue on GitHub.
