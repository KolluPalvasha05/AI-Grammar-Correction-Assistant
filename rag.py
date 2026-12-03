
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

# Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Connect to existing ChromaDB
db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings,
    collection_name="grammar_knowledge"
)

# Function to retrieve relevant grammar rules
def retrieve_rules(user_text):

    results = db.similarity_search(
        user_text,
        k=5
    )

    rules = "\n".join(
        [doc.page_content for doc in results]
    )

    return rules


# Test retrieval
if __name__ == "__main__":

    test_text = "She go to college every day."

    retrieved_rules = retrieve_rules(test_text)

    print("\nUser Input:")
    print(test_text)

    print("\nRetrieved Grammar Rules:")
    print(retrieved_rules)
