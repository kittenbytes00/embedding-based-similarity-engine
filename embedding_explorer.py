import openai
from chromadb import PersistentClient
from dotenv import load_dotenv

load_dotenv()

client = PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="roy_collection")


def get_embeddings(texts):
    response = openai.embeddings.create(
        input=texts,
        model="text-embedding-3-small"
    )
    return [d.embedding for d in response.data]


def data_ingestion():
    documents = [
        "All dogs are mammals",
        "All mammals are not dogs",
        "Some mammals love hiking",
        "Mammals are very active",
        "Mammals can live under the water and in the mountains",
        "Mammals can sing"
    ]

    document_embeddings = get_embeddings(documents)

    collection.add(
        embeddings=document_embeddings,
        documents=documents,
        ids=[f"doc_{i}" for i in range(len(documents))]
    )

    print("Stored documents in chroma vector db")


def create_embedding(query):
    query_embedding = get_embeddings([query])[0]
    print(query, "\n", query_embedding)
    print("Length =", len(query_embedding))
    return query_embedding


def fetch_similar_embeddings(query_embedding, fetch_size):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=fetch_size,
        include=['distances', 'documents']
    )


data_ingestion()

question = "What activities mammals like doing?"
embedded_question = create_embedding(question)

fetch_size = 3
result = fetch_similar_embeddings(
    query_embedding=embedded_question,
    fetch_size=fetch_size
)

for i in range(fetch_size):
    print(
        "\n**********",
        f"\nRank = {i+1}",
        f"\nVector document = {result['documents'][0][i]}",
        f"\nSquared Euclidean distance = {result['distances'][0][i]}",
    )