import pandas as pd
import numpy as np


def gerar_dados_sujos():
    data = {
        'data_venda': ['2026-03-01', '2026-03-01', '2026-03-02', '2026-03-03', '2026-03-03', '2026-03-04',
                       '2026-03-05'],
        'produto': ['Notebook Pro', 'Notebook Pro', 'Mouse Gamer', 'Monitor 4K', 'Monitor 4K', 'Teclado Mecânico',
                    'Mouse Gamer'],
        'categoria': ['Eletrônicos', 'Eletrônicos', 'Acessórios', 'Periféricos', 'Periféricos', 'Acessórios',
                      'Acessórios'],
        'quantidade': [1, 1, 5, 2, 2, 3, None],  # Erro: Valor nulo aqui
        'preco_unitario': [5000, 5000, 150, 1200, 1200, 350, 150],
        'custo_unitario': [3800, 3800, 70, 900, 900, 200, 70]
    }

    df = pd.DataFrame(data)
    # Adicionando uma linha duplicada para testar limpeza
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

    import os
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/vendas_brutas.csv', index=False)
    print("✅ Arquivo 'data/vendas_brutas.csv' gerado com sucesso!")


if __name__ == "__main__":
    gerar_dados_sujos()