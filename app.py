import chromadb
chroma_client = chromadb.Client()

from chromadb.utils import embedding_functions
default_ef = embedding_functions.DefaultEmbeddingFunction()

collecton_name = "test_collection"
collection = chroma_client.get_or_create_collection(collecton_name, embedding_function=default_ef)

# Define text documents
documents = [
    {"id": "doc1", "text": "Hello, world!"},
    {"id": "doc2", "text": "How are you today?"},
    {"id": "doc3", "text": "Goodbye, see you later!"},
    {"id": "test1", "text": "Test 1 Text"}
]

for doc in documents:
    collection.upsert(ids=doc["id"], documents=[doc["text"]])

query_text = "Shashi"
#query1 = "Shashi"
results = collection.query(
    query_texts=[query_text], # Chroma will embed this for you
    n_results=10 # how many results to return
)
print(results)
for idx, document in enumerate(results["documents"][0]):
    doc_id = results["ids"][0][idx]
    distance = results["distances"][0][idx]
    print(
        f" For the query: {query_text}, \n Found similar document: {document} (ID: {doc_id}, Distance: {distance})"
    )
