from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings.sentence_transformer import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS

import os

class NLPEngine:
    def __init__(self):
        self.llm = ChatOpenAI(model='gpt-4o-mini')

    def generate_response(self, user_input: str) -> str:
        prompt = ChatPromptTemplate.from_messages([
            ('system', 'You are a helpful and intelligent AI assistant. Your goal is to provide context-aware, helpful responses.'),
            ('human', '{input}')
        ])
        chain = prompt | self.llm
        return chain.invoke({'input': user_input}).content

class RAGEngine:
    def __init__(self, document_path: str = "app/data/knowledge.txt"):
        self.llm = ChatOpenAI(
            model='minimax/minimax-m2.5',
            temperature=0.3,
            api_key=os.getenv("OPENROUTER_API_KEY", "dummy_key"),
            base_url="https://openrouter.ai/api/v1"
        )
        self.embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vectorstore = self._build_vectorstore(document_path)
    
    def _build_vectorstore(self, document_path: str):
        if not os.path.exists(document_path):
            # Fallback empty store if no doc exist
            return FAISS.from_texts(["I am a helpful assistant."], self.embeddings)

        loader = TextLoader(document_path)
        docs = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        splits = text_splitter.split_documents(docs)
        return FAISS.from_documents(splits, self.embeddings)

    def generate_response(self, user_input: str) -> str:
        # Retrieve relevant docs manually
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
        docs = retriever.invoke(user_input)
        context = "\n\n".join([d.page_content for d in docs])
        
        system_prompt = (
            "You are an AI assistant. Use the following retrieved context to answer the user's question.\n"
            "If you don't know the answer based on the context, say you don't know politely.\n\n"
            f"Context:\n{context}"
        )
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}"),
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({"input": user_input})
        return response.content
