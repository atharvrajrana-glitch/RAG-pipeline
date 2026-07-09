import os 
from google import genai
from dotenv import load_dotenv
from models import search_chunks
from rag_1 import rerank_chunks

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def create_embedding(text):
    """Embeds only the incoming user question"""
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )
    return response.embeddings[0].values


def ask_question(question_text):
    
    query_vector = create_embedding(question_text)
    
    
    result = search_chunks(query_vector)

    best_3_chunks = rerank_chunks(query=question_text,retrieved_chunks=result,top_n_for_llm=3)

    context_text = "\n\n".join(best_3_chunks)
    # print(context_text)

    prompt= f"""
    You are a highly accurate corporate assistant. 
    Read the document snippets provided inside the <context> tags below.
    Answer the user's question using ONLY information from this context.
    If the answer cannot be found in the <context>, reply strictly with: "I don't have enough information to answer that."

    <context>
    {context_text}
    </context>

    User Question: {question_text}
    
    Answer:
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print(f"User question:{question_text}")
    final_llm_answer_string=  f"answer:{response.text}"
    # print(f"\n--- Results for: '{question_text}' ---")
    # for chunk, distance in result:
    #     print(f"\n[Distance: {distance:.4f}]")
    #     print(f"Text: {chunk}")
    return  best_3_chunks , final_llm_answer_string

if __name__ == "__main__":
    # You can change this text to anything you want, run it, and it will be instant!
    user_query = input("Enter question to ask: ")
    ask_question(user_query)