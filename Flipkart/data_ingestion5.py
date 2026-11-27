# Flipkart\data_ingestion5.py
#------------------------------
# This code is responsible for taking the documents and storing them in AstraDB
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_astradb import AstraDBVectorStore
# Flipkart\data_converter4.py
from Flipkart.data_converter4 import DataConverter
# Flipkart\config3.py
from Flipkart.config3 import Config

class DataIngestion:
    def __init__(self, config: Config):
        self.config = config
        
        # Initialize HuggingFace embeddings using the LangChain wrapper
        self.embedding_model = HuggingFaceEmbeddings(
            model_name=self.config.EMBEDDING_MODEL  # model_name only, no API key needed here
        )
        
        # Initialize AstraDB VectorStore
        self.vector_store = AstraDBVectorStore(
            embedding=self.embedding_model,
            collection_name="flipcart_database",
            api_endpoint=self.config.ASTRA_DB_API_ENDPOINT,
            token=self.config.ASTRA_DB_APPLICATION_TOKEN,
            namespace=self.config.ASTRA_DB_KEYSPACE,
        )

    def ingest(self, load_existing=True):
        # If load_existing is True, we connect to the existing vector store
        if load_existing:
            return self.vector_store

        # Convert CSV to Documents
        data_converter = DataConverter("data/flipkart_product_review.csv")
        docs = data_converter.convert()

        # Add documents to AstraDB (automatically converts to embeddings and stores)
        self.vector_store.add_documents(docs)
        return self.vector_store


if __name__ == "__main__":
    # Load configuration and initialize ingestion
    config = Config()
    data_ingestion = DataIngestion(config)
    
    # Start the ingestion process
    data_ingestion.ingest(load_existing=False)  # Set to True if you want to skip re-uploading