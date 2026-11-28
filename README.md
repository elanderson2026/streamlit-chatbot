# Streamlit AI Chatbot Demo

## Overview

This project is a chatbot built with Python and Streamlit. Users can enter questions and receive AI-generated responses in the same conversation window.

The project demonstrates how libraries, dependencies, package management, security practices, caching, and maintenance support an interactive application.

## Technologies Used

- **Python:** The programming language used to build the chatbot.
- **Streamlit:** Creates the interactive interface, including text inputs, buttons, and conversation displays.
- **OpenAI Python SDK:** Connects the application to an AI model for natural language responses and text generation.
- **pip:** Installs the Python packages needed to run the application.

## Main Application File

The main application file is `app.py`. It imports the required libraries, defines the interface and functions, processes user input, and displays responses.

Streamlit provides the user interface, while the AI model generates answers. The OpenAI SDK allows the Python application to communicate with the AI provider.

## Libraries and Dependencies

A **library** provides reusable functionality so developers do not have to build every feature from scratch.

A **dependency** is a package that an application needs to run. A library can also be a dependency. In this project, Streamlit and the OpenAI SDK are both libraries and dependencies.

The `requirements.txt` file lists the required packages and their versions. Clearly defining these requirements helps other developers install and run the application consistently.

## Installation and Setup

### 1. Install Python

Use Python 3.11 or newer.

### 2. Install the dependencies

Run this command from the project directory:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure AI access

Set `OPENAI_API_KEY` through your operating system's environment variables or your hosting platform's secret manager.

Never paste a real API key into the source code or upload it to GitHub. AI provider usage charges may apply.

### 4. Start the chatbot

```bash
python -m streamlit run app.py
```

Open the local address displayed by Streamlit in your browser.

## How to Use the Chatbot

1. Open the application.
2. Select an assistant role and response detail.
3. Enter a question in the chat input.
4. Read the response in the conversation window.
5. Continue asking questions or start a new chat.
6. Download the conversation if you want to keep a copy.

## Security and Access Control

Role-based access control (**RBAC**) assigns permissions according to a user's role. It helps ensure that only authorized people can access protected features or make changes.

RBAC is a security approach, not simply a package to install.

This demo does **not** implement application login or application-level RBAC. GitHub repository permissions control who can access or change the source code, but they do not control who can use the running chatbot.

Security practices for this project include:

- Keeping the assignment repository private.
- Giving collaborators only the permissions they need.
- Storing API keys outside the source code.
- Excluding credentials from GitHub.
- Adding authentication and server-enforced permissions before offering protected application features.

## Caching and Performance

Caching improves performance by reusing suitable resources or previously loaded data instead of repeating unnecessary work.

This demo reuses the AI client and caches public documentation. Private conversations and AI responses are not globally cached.

Conversation history is stored in session memory. Session memory is not permanent storage and may be cleared when the browser session ends. Users should download conversations they want to keep.

## Maintenance and Troubleshooting

Regular maintenance helps keep the chatbot reliable and useful.

If the chatbot stops responding or produces unexpected answers:

1. Check the network connection.
2. Check the AI provider's service status.
3. Verify API configuration, model availability, and usage limits.
4. Review errors without exposing credentials or private conversations.
5. Fix bugs and review dependency updates.
6. Check the affected behavior after making changes.

The application displays provider errors and allows users to retry an unanswered message.

AI-generated responses may be inaccurate and should be reviewed before use.

## Project Files

| File | Purpose |
| --- | --- |
| `app.py` | Main chatbot application and user interface |
| `requirements.txt` | Required Python packages and versions |
| `README.md` | Project overview and setup instructions |
| `ASSIGNMENT.md` | Additional explanations of project concepts |
| `.env.example` | Configuration variable names without credentials |
| `.gitignore` | Prevents credentials and generated files from being committed |

## Learning Outcomes

This project demonstrates how Python libraries and clearly defined dependencies support application development.

It also shows how an interactive interface, appropriate caching, security practices, and regular maintenance contribute to a reliable user experience.
