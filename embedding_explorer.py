from chromadb import PersistentClient
from dotenv import load_dotenv
from embeddings_handler import generate_embeddings

def fetch_similar_embeddings(question, collection):
    query_embedding = generate_embeddings(question)
    return collection.query(
        query_embeddings=query_embedding,
        n_results=3,
        include=['distances', 'documents']
    )

def main():
    load_dotenv()
    client = PersistentClient(path="./chroma_db")
    collection = client.get_collection(name="roy_collection")

    question = input("Type your question and press enter: ")

    #hard-coded question - comment if needed
    question = "What activities mammals like doing?"

    result = fetch_similar_embeddings(
    question=question,
    collection=collection
    )
    for docs, dists in zip(result['documents'],result['distances']):
        for doc,dist in zip(docs,dists):
            print(f"\nVector document = {doc}\n"
                  f"Squared Euclidean distance = {dist}")


if __name__ == "__main__":
    main()