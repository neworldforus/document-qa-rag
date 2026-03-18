# Document QA System (RAG Prototype)

## Overview
This project is a simple document question-answering system built using a Retrieval-Augmented Generation (RAG) style architecture.

It allows users to load a PDF document and ask questions about its content. The system extracts text, processes it into chunks, and uses an LLM to generate answers based on the document.

---

## How It Works

Pipeline:

PDF → Text Extraction → Chunking → Context Selection → LLM Answer Generation

1. Extract text from PDF using pypdf
2. Split text into chunks
3. Select context (currently first chunk)
4. Send context + user question to OpenAI API
5. Generate answer

---

## Project Structure
