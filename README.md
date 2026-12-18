
# Assignment 2 – AI and Machine Learning

 Question 1: Knowledge Rating

- LLM: B
- Deep Learning: B
- AI: B
- Machine Learning: B

B means I can code under supervision.

 Question 2: Architecture of an LLM-based Chatbot

An LLM-based chatbot consists of the following components:

1. User Interface: Allows users to ask questions.
2. Backend/API: Handles user requests and communicates with the model.
3. LLM Model: Understands questions and generates responses.
4. Prompt Engineering: Provides instructions and context to the model.
5. Conversation Memory: Maintains previous conversation history.
6. Knowledge Base: Provides additional information through documents.
7. Security and Monitoring: Protects user data and monitors chatbot performance.

High-level approach:

First, the user enters a question through the chatbot interface. The backend receives the question and prepares a prompt with relevant conversation history. The prompt is sent to the LLM, which generates a response. If additional information is needed, RAG retrieves relevant information from a knowledge base. Finally, the response is displayed to the user.

 Question 3: Vector Databases

A vector database stores information as numerical vectors called embeddings. These embeddings represent the meaning of text, images, or other data.

Vector databases help find similar information based on meaning rather than exact keyword matching.

Example problem:

I would build an AI chatbot that answers questions using company documents.

My choice:

I would choose FAISS (Facebook AI Similarity Search) for this project.

Reasons:

1. It is open-source and free.
2. It supports fast similarity searches.
3. It works well with Python.
4. It can search document embeddings efficiently.
5. It is suitable for AI document-search prototypes.

Implementation approach:

First, I would divide documents into smaller chunks. Then I would convert each chunk into embeddings using Sentence Transformers. I would store these embeddings in FAISS. When a user asks a question, I would convert the question into an embedding, search for similar document chunks, and send the retrieved information to the LLM to generate a relevant answer.
