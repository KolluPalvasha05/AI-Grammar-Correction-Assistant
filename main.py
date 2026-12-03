
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from rag import retrieve_rules

load_dotenv()

# Connect to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2,
    max_retries=2
)

def grammar_assistant(user_text):

    # Retrieve relevant grammar rules
    rules = retrieve_rules(user_text)

    prompt = f"""
You are an AI Grammar Correction Assistant.

Original Text:
{user_text}

Relevant Grammar Rules:
{rules}

Perform these tasks:

1. Grammar error detection and explanation.
2. Spelling correction.
3. Punctuation correction.
4. Sentence restructuring without changing meaning.
5. Vocabulary improvement suggestions.
6. Provide formal and informal versions.
7. Show before-and-after comparison.

Use natural and conversational language while maintaining clarity.

Important:
- Preserve the original meaning.
- Do not invent information.
- Explain mistakes in simple language.
- Separate necessary corrections from optional suggestions.

Display the results under clear headings.
"""

    response = llm.invoke(prompt)

    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        return "\n".join(
            item["text"]
            for item in response.content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return response.content


print("================================")
print(" AI GRAMMAR CORRECTION ASSISTANT")
print("================================")

while True:

    user_text = input("\nEnter your text (or type exit): ")

    if user_text.lower() == "exit":
        print("Thank you for using the assistant!")
        break

    if not user_text.strip():
        print("Please enter some text.")
        continue
    word_count = len(user_text.split())
    character_count = len(user_text)

    print("\n========== TEXT STATISTICS ==========")
    print("Word Count:", word_count)
    print("Character Count:", character_count)

    print("\nCorrecting your text...")

    try:
        result = grammar_assistant(user_text)
        print("\n========== RESULTS ==========")
        print(result)

    except Exception as e:
        print("Error:", e)
