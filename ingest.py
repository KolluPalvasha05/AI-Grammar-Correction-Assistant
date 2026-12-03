
import os
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load API key
load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("Gemini API key not found in .env file")

# Step 1: Read grammar knowledge
with open("grammar_rules.txt", "r", encoding="utf-8") as file:
    text = file.read()

if not text.strip():
    raise ValueError("grammar_rules.txt is empty")

print("Grammar knowledge loaded successfully!")

# Step 2: Split text into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.create_documents([text])

print("Total chunks created:", len(chunks))

# Step 3: Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

print("Embedding model initialized!")

# Step 4: Store embeddings in ChromaDB
db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db",
    collection_name="grammar_knowledge"
)

print("Grammar knowledge stored in ChromaDB successfully!")
print("RAG ingestion completed!")
