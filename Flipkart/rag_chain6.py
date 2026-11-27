# Flipkart\rag_chain6.py
#---------------------------
# This file creates a RAG chain using LangChain and Groq

from langchain_groq import ChatGroq
from langchain_classic.chains import create_history_aware_retriever
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
# Flipkart\config3.py
from Flipkart.config3 import Config

class RagChainBuilder:
    def __init__(self, vector_store):
        # Getting context from vector store
        self.vector_store = vector_store
        # Initialize llm model
        self.llm = ChatGroq(
            model=Config.RAG_MODEL,
            temperature=0.5,  # lower the temperature for more accurate responses
            api_key=Config.GROQ_API_KEY
        )
        # History store to track message history for sessions
        self.history_store = {}

    # private method to get history
    def _get_history(self, session_id: str) -> BaseChatMessageHistory:
        # If session_id is not in history_store, create a new ChatMessageHistory object
        if session_id not in self.history_store:
            self.history_store[session_id] = ChatMessageHistory()
        return self.history_store[session_id]

    def create_rag_chain(self):
        # Convert vector_store into retriever
        retriever = self.vector_store.as_retriever(
            search_kwargs={
                "k": 3  # Number of top k documents to retrieve
            }
        )

        # Define prompts
        context_prompt = ChatPromptTemplate.from_messages([
            ("system", "Given the chat history and user question, rewrite it as a standalone question."),
            MessagesPlaceholder(variable_name="chat_history"), 
            ("human", "{input}")  
        ])
        
        qa_prompt = ChatPromptTemplate.from_messages([
            ("system", """You're an e-commerce bot answering product-related queries using reviews and titles.
                          Stick to context. Be concise and helpful.\n\nCONTEXT:\n{context}\n\nQUESTION: {input}"""),
            MessagesPlaceholder(variable_name="chat_history"), 
            ("human", "{input}")  
        ])
        
        # Create retriever for previous chat history
        history_aware_retriever = create_history_aware_retriever(self.llm, retriever, context_prompt)

        # Create question-answer chain
        qa_chain = create_stuff_documents_chain(self.llm, qa_prompt)

        # Combine everything to create RAG chain
        rag_chain = create_retrieval_chain(history_aware_retriever, qa_chain)

        # Return runnable with message history
        return RunnableWithMessageHistory(
            rag_chain,
            self._get_history,
            input_messages_key="input",
            history_messages_key="chat_history",
            output_messages_key="answer"
        )