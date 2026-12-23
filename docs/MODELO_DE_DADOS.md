# Modelo de dados resumido

Modelo conceitual, simplificado para a vitrine.

```mermaid
erDiagram
    LICITACAO ||--|{ ITEM : contem
    LICITACAO ||--o{ REVISAO : passa_por
    ITEM ||--o| RESULTADO : encerra_com

    LICITACAO {
        string identificador
        date abertura
        string situacao
    }
    ITEM {
        string descricao
        string unidade
        int quantidade
    }
    REVISAO {
        string autor
        datetime quando
        string decisao
        string motivo
    }
    RESULTADO {
        string vencedor
        decimal preco_unitario
        date data
    }
```
