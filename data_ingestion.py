from chromadb import PersistentClient
from dotenv import load_dotenv
from embeddings_handler import generate_embeddings

def data_ingestion(collection):
    documents = [
        "All dogs are mammals",
        "All mammals are not dogs",
        "Some mammals love hiking",
        "Mammals are very active",
        "Mammals can live under the water and in the mountains",
        "Mammals can sing"
    ]

    document_embeddings = generate_embeddings(documents)

    collection.add(
        embeddings=document_embeddings,
        documents=documents,
        ids=[f"doc_{i}" for i in range(len(documents))]
    )

    print("Stored documents in chroma vector db")


def main():
    load_dotenv()
    client = PersistentClient(path="./chroma_db")
    collection = client.get_or_create_collection(name="roy_collection")
    data_ingestion(collection)

if __name__ == "__main__":
    main()