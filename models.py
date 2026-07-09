
from db import connection

cur = connection.cursor()

cur.execute(""" CREATE EXTENSION IF NOT EXISTS vector""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS documents_chunks( 
        id SERIAL PRIMARY KEY ,
        chunk_text TEXT,
        embedding VECTOR(3072)
        ); 
    """)



def save_chunks(chunks,embeddings):
    for chunk , vector in zip(chunks,embeddings):
        cur.execute(
            """ 
            INSERT INTO documents_chunks(chunk_text , embedding)
            VALUES (%s , %s)
            """,
            (chunk,vector)
    )
    connection.commit()
    cur.close()


def search_chunks(query_embedding, top_k=30):
    cur.execute(
        """
        SELECT 
            chunk_text,
            embedding <=> %s::vector AS distance
        FROM documents_chunks
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
        """,
        (query_embedding, query_embedding, top_k)
    )

    return cur.fetchall()

# def perform_keyword_search(query_text,limit=5):
#     """Performs BM25 search and returns ranked document IDs and scores"""
#     query_embedding = create_embedding(query_text)

#     hybrid_sql="""
#     WITH  vector_matches AS(
#         SELECT id, chunk_text,
#                ROW_NUMBER() OVER (ORDER BY embedding <=> %s) as rank
#         FROM documents_chunks
#         ORDER BY embedding <=> %s
#         LIMIT 20 
#     ),
#     keyword_matches AS (
#        SELECT id , chunk_text,
#             ROW_NUMBER() OVER (ORDER BY content <@> %s::text) as rank
#         FROM documents_chunks 
#         ORDER BY chunk_text <@> to_bm25query(%s)
#         LIMIT 20   
#     )
#     SELECT 
#         COALESCE(v.id , k.id) as id,
#         COALESCE(v.chunk_text , k.chunk_text) as content,
#         (COALESCE(1.0 / (60 + v.rank), 0.0) + COALESCE(1.0 / (60 + k.rank), 0.0)) as rrf_score
#         FROM vector_matches v 
#         FULL OUTER JOIN  keyword_matches k ON v.id = k.id
#         ORDER BY rrf_score DESC
#         LIMIT %s;
#         """
#     result=[]
#     cur.execute(hybrid_sql,(
#         str(query_embedding),
#         str(query_embedding),
#         query_text , 
#         query_text,
#         limit
#     ))
#     for row in cur.fetchall():
#         result.append({
#             "id":row[0],
#             "text":row[1],
#             "score":round(row[2],4)
#         })
#     return result
    
connection.commit()
connection.close