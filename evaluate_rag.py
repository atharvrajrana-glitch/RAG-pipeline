from test_eval_set import apple_eval_dataset
from user_q import ask_question
import numpy as np
import re

def clean_text(text:str)-> str:
    return re.sub(r'\W+', '',text.lower())

def compute_precision(retrieved_doc , golden_context):
    if len(retrieved_doc) == 0: return 0.0

    clean_gold = clean_text(golden_context[0])

    correct_count = sum(1 for chunk in retrieved_doc if clean_gold in clean_text(chunk) )

    return correct_count / len(retrieved_doc)

def compute_recall(retrieved_doc , golden_context):
    if len(golden_context) == 0: return 0.0
    clean_gold = clean_text(golden_context[0])
    found = any(clean_gold in clean_text(chunk)  for chunk in retrieved_doc)
    return 1.0 if found else 0.0

def compute_mean_average_precision(retrieved_doc,golden_context):
    clean_gold = clean_text(golden_context[0])
    correct_retrieved_documents = [1 if clean_gold in clean_text(x) else 0 for x in retrieved_doc]
    precision_at_k = [sum(correct_retrieved_documents[:i+1]) / (i + 1 ) for i , v in enumerate(correct_retrieved_documents) if v==1]

    if not precision_at_k:
        return 0.0
    return np.mean(precision_at_k)



def run_evals(retrieved_documents, golden_documents):
    precision = round(compute_precision(retrieved_documents, golden_documents),2)
    recall = round(compute_recall(retrieved_documents, golden_documents),2)
    map = round(compute_mean_average_precision(retrieved_documents, golden_documents),2)
    results = {'precision': [precision],
                 'recall': [recall],
                 'map': [map]}
    for k,v in results.items():
        print(f"{k}: {v[0]}")
    return precision, recall, map


def run_full_pipeline_test():
    print(f"starting test{len(apple_eval_dataset)}")

    total_p , total_r , total_map = 0,0,0

    for i , item in enumerate(apple_eval_dataset[:5]):
        print(f"question{i+1}")

        retrieved_chunks, answer = ask_question(item["question"])

        p , r, map_score = run_evals(retrieved_chunks,[item["golden_context"]])

        total_p += p
        total_r += r 
        total_map += map_score

    print("\n")

    num_q = len(apple_eval_dataset)
    print("FINAL AVERAGE SCORES")
    print(f"Overall Precision: {round(total_p / num_q, 2)}")
    print(f"Overall Recall:    {round(total_r / num_q, 2)}")
    print(f"Overall MAP:       {round(total_map / num_q, 2)}")


if __name__ == "__main__":
    run_full_pipeline_test()

