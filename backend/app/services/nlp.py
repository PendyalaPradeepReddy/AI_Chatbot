from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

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
