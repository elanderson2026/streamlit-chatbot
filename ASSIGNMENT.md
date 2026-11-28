# Chatbot Assignment Guide

## Project Overview

This chatbot demonstrates how Python, Streamlit, and the OpenAI Python SDK work together to create an interactive application.

Users enter questions through the Streamlit interface. The application sends the conversation to an AI model and displays the generated response in the same window.

## Python and app.py

Python is the programming language used for this project.

The main file, `app.py`, imports libraries, defines functions, creates interactive controls, manages conversation history, and communicates with the AI provider.

## Streamlit

Streamlit is a Python library for building interactive web applications.

This project uses Streamlit to provide:

- A text input for questions.
- A conversation display for questions and responses.
- An assistant-role selector.
- A slider for response detail.
- Buttons to start a new chat or retry a failed request.
- A download button for saving a conversation.

Streamlit creates the interface; it does not generate the AI responses itself.

## OpenAI Python SDK

The OpenAI Python SDK connects the application to an AI model.

The model processes the conversation and generates text. The application streams that text into the interface so users can see the response as it arrives.

AI-generated answers may be inaccurate and should be reviewed before use.

## Libraries and Dependencies

A library provides reusable tools and functionality.

A dependency is a package that an application requires to run. A library can also be a dependency.

Streamlit and the OpenAI SDK are both libraries and direct dependencies of this project. They also rely on other packages called transitive dependencies.

## requirements.txt and pip

The `requirements.txt` file lists the project's direct dependencies and their versions.

Install them with:

    python -m pip install -r requirements.txt

Using a requirements file makes installation more consistent. Pinning direct dependencies does not fully lock every transitive dependency.

Start the application with:

    python -m streamlit run app.py

An API key must be configured securely before the chatbot can generate responses.

## Session State

Streamlit reruns the Python script when users interact with controls.

The application uses `st.session_state` to retain conversation history between these reruns.

Session state is not a database or permanent storage. Refreshing or disconnecting may clear the conversation. Users can download a conversation they want to keep.

## Caching

Caching can improve performance by avoiding unnecessary repeated work.

This project uses:

- `st.cache_resource` to reuse the AI client and its network connections.
- `st.cache_data` to cache this public assignment guide.

Private conversations and model responses are not globally cached. Shared caching of private chat content could expose information to other users.

Caching and permanent storage serve different purposes.

## Security and Access Control

Role-based access control, or RBAC, assigns permissions according to a user's role.

GitHub repository permissions control who can access or modify source code. They do not control who can use the running chatbot.

This demo does not implement application login or application-level RBAC. The assistant-role selector changes the AI's instructions; it does not grant security permissions.

Security practices include:

- Keeping the assignment repository private.
- Giving collaborators only the access they need.
- Keeping API keys out of source code and GitHub.
- Avoiding confidential information in chat.
- Adding authentication and server-enforced permissions before offering protected application features.

## Error Handling

The application displays an error when it cannot reach the AI provider, encounters a usage limit, or receives an unsuccessful response.

An unanswered user message remains available for retry. Failed requests are not saved as successful assistant responses.

## Maintenance and Troubleshooting

If the chatbot stops responding:

1. Check the network connection.
2. Check the AI provider's service status.
3. Verify the API configuration and model availability.
4. Check billing and usage limits.
5. Review relevant errors without exposing credentials or private conversations.
6. Fix bugs and review dependency updates.
7. Check the affected behavior after making changes.

## Learning Summary

This project demonstrates how reusable libraries, clearly defined dependencies, interactive controls, session state, appropriate caching, and error handling support a Python application.

It also distinguishes between implemented demo features and additional protections needed for production use.
