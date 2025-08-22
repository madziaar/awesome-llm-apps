# Import necessary libraries
import os
import logging
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.ollama import Ollama
from phi.knowledge.pdf import PDFUrlKnowledgeBase
from phi.vectordb.qdrant import Qdrant
from phi.embedder.ollama import OllamaEmbedder
from phi.playground import Playground, serve_playground_app
import qdrant_client

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables from .env file
load_dotenv()

# Define the collection name for the vector database
collection_name = "thai-recipe-index"
qdrant_url = os.getenv("QDRANT_URL", "http://localhost:6333/")

# Set up Qdrant as the vector database with the embedder
vector_db = Qdrant(
    collection=collection_name,
    url=qdrant_url,
    embedder=OllamaEmbedder()
)

# Define the knowledge base with the specified PDF URL
knowledge_base = PDFUrlKnowledgeBase(
    urls=["https://phi-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf"],
    vector_db=vector_db,
)

# Function to check if the collection exists and has documents
def collection_exists_and_has_documents(client: qdrant_client.QdrantClient, collection_name: str) -> bool:
    try:
        collection_info = client.get_collection(collection_name=collection_name)
        return collection_info.points_count > 0
    except Exception:
        return False

# Load the knowledge base only if the collection doesn't exist or is empty
qdrant_client_instance = qdrant_client.QdrantClient(url=qdrant_url)
if not collection_exists_and_has_documents(qdrant_client_instance, collection_name):
    logger.info(f"Collection '{collection_name}' not found or is empty. Loading knowledge base.")
    knowledge_base.load(recreate=True, upsert=True)
else:
    logger.info(f"Collection '{collection_name}' already exists and has documents. Skipping knowledge base loading.")

# Create the Agent using Ollama's llama3.2 model and the knowledge base
agent = Agent(
    name="Local RAG Agent",
    model=Ollama(id="llama3.2"),
    knowledge_base=knowledge_base,
    description="This agent can answer questions about Thai recipes from the provided document.",
    instructions=[
        "You are an expert on Thai cuisine.",
        "When a user asks a question, you will answer based on the information in the provided Thai recipe PDF.",
        "If the information is not in the PDF, you should say that you don't have that information."
    ]
)

# UI for RAG agent
app = Playground(agents=[agent]).get_app()

# Run the Playground app
if __name__ == "__main__":
    serve_playground_app("local_rag_agent:app", reload=True)
