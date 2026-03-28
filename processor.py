import pandas as pd


class SalesProcessor:
    def __init__(self, path):
        self.path = path

    def process(self):
        # 1. Carregamento
        df = pd.read_csv(self.path)

        # 2. Limpeza (Essencial para o currículo!)
        df = df.drop_duplicates()
        df['quantidade'] = df['quantidade'].fillna(1)  # Preenche nulos com 1

        # 3. Cálculos de Negócio (KPIs)
        df['receita'] = df['quantidade'] * df['preco_unitario']
        df['lucro'] = df['receita'] - (df['quantidade'] * df['custo_unitario'])

        # Consolidação para a IA
        metrics = {
            "faturamento_total": df['receita'].sum(),
            "lucro_total": df['lucro'].sum(),
            "margem_percentual": (df['lucro'].sum() / df['receita'].sum()) * 100,
            "top_produto": df.groupby('produto')['receita'].sum().idxmax(),
            "melhor_categoria": df.groupby('categoria')['receita'].sum().idxmax(),
            "ticket_medio": df['receita'].mean()
        }
        return metrics