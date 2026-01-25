import argparse
from ingestion import process_pdf
from service import GeminiService
from database import MongoManager

def main():
    # 1. Setup the Command Line Argument Parser
    parser = argparse.ArgumentParser(description="Chat with a PDF using Gemini and MongoDB.")
    
    # Add the arguments the user can provide
    parser.add_argument("--pdf", type=str, required=True, help="URL to the PDF file")
    parser.add_argument("--query", type=str, required=True, help="The question you want to ask the PDF")
    
    # Parse the arguments from the terminal
    args = parser.parse_args()

    # 2. Initialize Services
    gemini = GeminiService()
    db = MongoManager()

    # 3. Run the RAG Pipeline
    print(f"\n[1/4] Processing PDF: {args.pdf}")
    docs = process_pdf(args.pdf)
    
    print(f"[2/4] Generating embeddings and saving to MongoDB...")
    docs_to_insert = [
        {
            "text": d.page_content,
            "embedding": gemini.get_embedding(d.page_content)
        } for d in docs
    ]
    db.insert_documents(docs_to_insert)
    db.create_vector_index()

    print(f"[3/4] Searching for: {args.query}")
    query_vector = gemini.get_embedding(args.query, input_type="query")
    results = db.vector_search(query_vector)
    context = " ".join([r['text'] for r in results])

    print(f"[4/4] Generating answer...")
    answer = gemini.generate_answer(args.query, context)
    
    print("\n" + "="*20 + " ANSWER " + "="*20)
    print(answer)
    print("="*48 + "\n")

if __name__ == "__main__":
    main()