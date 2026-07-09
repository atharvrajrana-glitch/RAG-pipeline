import os 
import re
import time
import numpy as np 
import fitz
from google import genai
from dotenv import load_dotenv
from models import save_chunks
from flashrank import Ranker,RerankRequest


ranker = Ranker()


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def extract_text_from_pdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    accumulated_text = ""
    for page in doc[2:]:
        rect = page.rect
        clip = fitz.Rect(
            rect.x0,
            rect.y0 + rect.height * 0.1,
            rect.x1,
            rect.y1 - rect.height * 0.1
        )
        text = page.get_text("text", clip=clip)
        accumulated_text += text + "\n"
    return accumulated_text

def chunk_text_overlap(text, chunk_size=850, overlap=150):
    clean_text = " ".join(text.split())
    chunks = []
    start = 0 
    while start < len(clean_text):
        end = start + chunk_size
        chunks.append(clean_text[start:end])
        start = end - overlap
    return chunks

def semantic_chunking(text:str , similarity_threshold:float = 0.65) -> list[str]:

    sentence_ending = re.compile(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s+')
    sentence = sentence_ending.split(text.strip())

    if len(sentence) <= 1:
        return sentence
    
    embedding = create_embedding(sentence)
    
    chunks=[]
    current_chunk = [sentence[0]]

    for i in range(len(sentence)-1):
        vec_a = embedding[i]
        vec_b = embedding[i+1]

        dot_product= np.dot(vec_a,vec_b)
        norm_a = np.linalg.norm(vec_a)
        norm_b = np.linalg.norm(vec_b)

        similarity = dot_product / (norm_a * norm_b) if (norm_a * norm_b) > 0 else 0

        if similarity < similarity_threshold:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentence[i + 1]]
        else:
            current_chunk.append(sentence[i+1])
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    return chunks 

def rerank_chunks(query:str, retrieved_chunks:list,top_n_for_llm:int=3)->list:
    """
    Takes raw retrieved chunks, re-ranks them based on the query, 
    and returns the top_n most informative chunks for the LLM.
    """
    passages=[]
    for i , chunks in enumerate(retrieved_chunks):
        passages.append({
            "id":i,
            "text":str(chunks)
        })
    rerank_request=RerankRequest(query=query,passages=passages)
    reranker_result = ranker.rerank(rerank_request)

    top_result = reranker_result[:top_n_for_llm]

    final_chunks_for_llm = [item["text"] for item in top_result]

    return final_chunks_for_llm

if __name__ == "__main__":
    sample_pdf = "Business-Conduct-Policy.pdf"

    try:
        print(f"Extracting and embedding {sample_pdf}...")
        extracted_data = extract_text_from_pdf(sample_pdf)
        chunks = semantic_chunking(extracted_data)

        embeddings = []
        for chunk in chunks:
            try:
                time.sleep(0.65)
                result = client.models.embed_content(
                    model="gemini-embedding-2",
                    contents=chunk
            )
                embeddings.append(result.embeddings[0].values) 
            except ResourceExhausted:
                print("Hit rate limit. Sleeping for 30 seconds...")
                time.sleep(30)

        save_chunks(chunks, embeddings)
        print("Successfully saved all document chunks to the database!")
        
    except FileNotFoundError:
        print("Error: The PDF file was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")