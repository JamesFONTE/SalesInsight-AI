import os
from processor import SalesProcessor
from ai_analyst import AIAnalyst
from config import DATA_INPUT, REPORT_OUTPUT


def run():
    print("🚀 Iniciando Pipeline SalesInsight AI...")

    # 1. Verificar se o dado existe
    if not os.path.exists(DATA_INPUT):
        print("❌ Erro: Arquivo de dados não encontrado! Rode 'gerar_csv.py' primeiro.")
        return

    # 2. Processamento
    print("📊 Processando indicadores com Pandas...")
    proc = SalesProcessor(DATA_INPUT)
    kpis = proc.process()

    # 3. Inteligência Artificial
    print(f"🤖 Solicitando análise estratégica ao {os.getenv('MODEL_NAME')}...")
    analyst = AIAnalyst()
    relatorio = analyst.analyze(kpis)

    # 4. Exportação
    os.makedirs('reports', exist_ok=True)
    with open(REPORT_OUTPUT, "w", encoding="utf-8") as f:
        f.write(relatorio)

    print(f"\n✅ Pipeline finalizado! Relatório disponível em: {REPORT_OUTPUT}")


if __name__ == "__main__":
    run()