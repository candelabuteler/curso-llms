from app.services.agents.base_agent import BaseAgent
from app.services.langchain_service import LanchainService


class QuestionEvaluator(BaseAgent):
    layer = 'question_evaluator'

    def __init__(self):
        self.langchain_service = LanchainService()

    def generateResponse(self, input_text, layer):
        respuesta = self.langchain_service.chat(self, input_text, "")
        return respuesta
    
    