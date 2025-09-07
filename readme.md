# FAISS PDF Semantic Search

## Description
This project implements a **semantic search system over PDF documents** using **LangChain, FAISS, and HuggingFace embeddings**.  
It allows you to query a knowledge base (e.g., a book like *The Little Prince*) and retrieve the most relevant text passages without relying on external APIs.  

Unlike previous RAG implementations that require the OpenAI API, this version is **fully offline** and free to use.

---

## Features
- Load multiple PDF files automatically from the `data/` folder.  
- Split documents into **chunks** for better context handling.  
- Generate embeddings locally with HuggingFace (`all-MiniLM-L6-v2`).  
- Store embeddings in a **FAISS vector database**.  
- Perform semantic search by asking natural language questions.  
- Works **100% offline** – no API keys required.  

---

## Project Structure
├── data/ # Folder with PDF documents (e.g., The Little Prince)
├── main.py # Main script
├── requirements.txt # Dependencies
└── README.md # Documentation

---

## Installation
Clone the repository and install dependencies:
pip install -r requirements.txt

## How to Use
Place your PDF documents inside the data/ folder.

Run the main script:
python main.py

Type your question in natural language (example in Portuguese or English):

Input your question: e.g. O que a raposa disse ao pequeno príncipe sobre sua rosa? (What the fox told little prince about his rose?)
The system will return the top relevant passages:

## Technologies Used
Python 3.10+

LangChain – framework for LLM applications

FAISS – vector similarity search library

Sentence Transformers – HuggingFace embeddings (all-MiniLM-L6-v2)

dotenv – environment management


## License
This project is for educational and portfolio purposes only.
All documents used (e.g., The Little Prince) are included as examples and should be replaced with your own PDFs for production use.