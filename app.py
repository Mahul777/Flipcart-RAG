# app.py
#----------------
# This file runs the Flask web application
# this file is backend for the web application


from flask import Flask, render_template, request, Response,Config
from prometheus_client import Counter, generate_latest
# Flipkart\data_ingestion5.py
from Flipkart.data_ingestion5 import DataIngestion
# Flipkart\config3.py
from Flipkart.config3 import Config
# Flipkart\rag_chain6.py
from Flipkart.rag_chain6 import RagChainBuilder
# load_dotenv()
from dotenv import load_dotenv
load_dotenv()

# object of counter class 
# Every time someone visits the home page, the counter goes up by 1 
# REQUEST_COUNT = Counter("http_request_total","Total HTTP Request")
REQUEST_COUNT = Counter("http_request_total","Total HTTP Request")

# Initialize the app
def create_app():
    # Initialize the Flask app
    app = Flask(__name__, template_folder='templates')
    
    # Load the vector store
    vector_store = DataIngestion(Config()).ingest(load_existing=True)
    
    # Initialize RagChainBuilder without session_id in constructor
    rag_chain = RagChainBuilder(vector_store).create_rag_chain()  # No session_id passed here
    
    # Build app routes
    @app.route("/")
    def index():
        REQUEST_COUNT.inc()
        return render_template("index.html")   # Loading UI page
    
    # Asking question and getting an answer
    @app.route("/get", methods=["POST"])
    def get_response():
        question = request.form["msg"]
        session_id = "user_session"  # You can dynamically generate this or use a fixed session ID
        
        # Ensure the session_id is passed correctly during invoke()
        answer = rag_chain.invoke(
            {"input": question},
            config={"session_id": session_id}  # Pass session_id when invoking
        )["answer"]

        return answer
    # Route to expose metrics 
    @app.route("/metrics")
    def metrics():
        return Response(generate_latest(), mimetype="text/plain")

    return app


# Run the app
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000, host="0.0.0.0")