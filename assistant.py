
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from rag import retrieve_rules

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2
)

def grammar_assistant(user_text, tone, language):

    rules = retrieve_rules(user_text)

    
    prompt = f"""
You are an AI Grammar Correction Assistant.

Original Text:
{user_text}

Relevant Grammar Rules:
{rules}

Selected Writing Tone:
{tone}

Selected Output Language:
{language}

Perform these seven tasks:

1. Grammar error detection and explanation.
2. Spelling correction.
3. Punctuation correction.
4. Sentence restructuring.
5. Vocabulary improvement.
6. Formal and informal versions.
7. Before-and-after comparison.

MULTILINGUAL INSTRUCTIONS:

- Understand the input even if it is written in Hindi or Telugu.
- Correct the text according to the grammar of its language.
- Provide the corrected text in the selected output language.
- Explain grammar mistakes in simple English.
- If translation is needed, preserve the original meaning.
- Do not translate unnecessarily when the input is already in the selected language.

TONE GUIDELINES:

- Formal: Polite and grammatically correct.
- Informal: Natural and conversational.
- Professional: Clear workplace language.
- Simple English: Easy words and short sentences.

Use natural and conversational language while maintaining clarity.
Preserve the original meaning.
Do not invent information.

Organize your response using clear headings.
"""
    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        return "\n".join(
            item["text"]
            for item in response.content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return response.content
