# 🤖 Multi-Step Content Creation Agent

An AI-powered multi-agent content creation system that automates the process of planning, researching, writing, and reviewing content using Python and Groq LLMs.

## 📌 Project Overview

The Multi-Step Content Creation Agent uses multiple specialized AI agents to generate high-quality articles based on a given topic.

Instead of relying on a single AI prompt, the system divides the content creation process into four independent stages.

## ✨ Features

- **Planner Agent:** Creates a structured content plan.
- **Researcher Agent:** Collects relevant information using web search.
- **Writer Agent:** Generates informative articles using research results.
- **Reviewer Agent:** Reviews grammar, clarity, accuracy, structure, and engagement.
- **Automated Workflow:** Connects all agents through a single main program.
- **File Output:** Saves the final reviewed article as `final_article.txt`.

## 🛠️ Technologies Used

- Python
- Groq API
- Large Language Models (LLMs)
- DDGS (DuckDuckGo Search)
- Python-dotenv

## 📂 Project Structure

```text
Multi-Step-Content-Agent/
│
├── planner.py
├── researcher.py
├── writer.py
├── reviewer.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AathmikaS/Multi-Step-Content-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd Multi-Step-Content-Agent
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.env` file in the project root directory.

Add your API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from: https://console.groq.com/keys

**Important:** Never upload your `.env` file or share your API key publicly.

## ▶️ How to Run

Run the main application:

```bash
python main.py
```

Enter your desired content topic when prompted.

The system will automatically execute the four agents and save the final reviewed article.

## 🔄 Workflow

1. User enters a content topic.
2. Planner Agent creates a content plan.
3. Researcher Agent gathers relevant information.
4. Writer Agent generates an article.
5. Reviewer Agent checks and improves the article.
6. Final reviewed content is saved in `final_article.txt`.

## 📄 Output

The application generates a final article containing:

- Attractive title
- Introduction
- Main headings and paragraphs
- Important points
- Conclusion
- Reviewed and improved content

## 🎯 Project Objective

The main objective of this project is to understand multi-agent AI systems and demonstrate how multiple specialized AI agents can collaborate to automate a real-world content creation workflow.

