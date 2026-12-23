# Arquitetura conceitual

```mermaid
stateDiagram-v2
    [*] --> Coletada
    Coletada --> Arquivada: fora do portfólio
    Coletada --> EmRevisao: cabe no portfólio
    EmRevisao --> Arquivada: descartada com motivo
    EmRevisao --> Acompanhada: aprovada por uma pessoa
    Acompanhada --> Encerrada: resultado publicado
    Encerrada --> [*]
    Arquivada --> [*]
```

## Camadas

| Camada | Responsabilidade |
| --- | --- |
| Coleta | ler publicações públicas sem duplicar |
| Filtro | comparar os itens com o portfólio |
| Revisão | registrar quem decidiu, quando e por quê |
| Histórico | guardar vencedores e preços por item |
