from langchain_core.prompts import ChatPromptTemplate
from src.llm.model import get_ollama_model


class BaseAgent:

    def __init__(self, prompt: str, output_schema=None):
        self.prompt = ChatPromptTemplate.from_template(prompt)

        llm = get_ollama_model()

        if output_schema:
            self.llm = llm.with_structured_output(output_schema)
        else:
            self.llm = llm

        self.chain = self.prompt | self.llm

    def invoke(self, variables: dict):
        response = self.chain.invoke(variables)

        if hasattr(response, "model_dump"):
            return response

        return response.content