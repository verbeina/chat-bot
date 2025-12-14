# Windows Support Chatbot

A lightweight Streamlit app that provides quick, structured troubleshooting guidance for common Windows issues such as networking, performance, blue screens, updates, and sign-in problems.

## Features
- Conversational UI with persisted chat history per browser session.
- Keyword-based routing to targeted Windows troubleshooting steps.
- Sidebar tips to help users share the right diagnostic context.
- Safe fallback response that asks for more detail when no topic matches.

## Getting started
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open the provided local URL in your browser, describe your Windows issue, and the assistant will propose next steps.

## How it works
- The app maintains a small knowledge base of Windows support topics and matches user messages with regex keywords.
- Each topic returns concise, actionable steps (e.g., commands, UI paths) tailored to that issue.
- When no match is found, the assistant requests more detail to refine troubleshooting.

## Notes
- Commands are provided for reference; ensure you understand them before running with administrator privileges.
- The app runs locally and does not call external services.
