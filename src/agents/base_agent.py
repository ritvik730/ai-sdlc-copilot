
from langchain_core.prompts import ChatPromptTemplate

from src.llm.model import get_ollama_model

class BaseAgent:

    def __init__(self, prompt:str ):
        self.prompt = ChatPromptTemplate.from_template(prompt)
        self.llm = get_ollama_model()
        self.chain = self.prompt | self.llm

    
    def invoke(self, variables:dict):
        response = self.chain.invoke(variables)

        return response.content
