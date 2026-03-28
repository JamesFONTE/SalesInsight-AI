from google import genai
from config import API_KEY, MODEL_NAME


class AIAnalyst:
    def __init__(self):
        self.client = genai.Client(api_key=API_KEY)

    def analyze(self, metrics):
        # Prompt de Engenharia: Definindo um papel para a IA
        system_instruction = "Você é um Chief Financial Officer (CFO) focado em eficiência."

        prompt = f"""
        {system_instruction}
        Analise estes resultados financeiros do último período:
        {metrics}

        Gere um relatório estruturado com:
        - Resumo Executivo (Máximo 3 linhas).
        - Análise de Rentabilidade (Comente a margem de lucro).
        - Plano de Ação (Sugestão prática para o produto estrela).

        Responda em Português com tom executivo e use formatação Markdown.
        """

        response = self.client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text