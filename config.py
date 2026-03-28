import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
DATA_INPUT = "data/vendas_brutas.csv"
REPORT_OUTPUT = "reports/insight_comercial.md"