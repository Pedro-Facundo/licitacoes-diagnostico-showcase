# Monitoramento de licitações de diagnóstico

Acompanha licitações públicas do segmento de diagnóstico, filtra as que cabem no portfólio, passa por revisão humana e guarda vencedores e preços para embasar propostas.

> *Monitoring of public tenders in the diagnostics segment: portfolio filtering, human review and a history of winners and prices to support proposals. This public repository is a sanitized showcase: the production system and its data are private, and every example here is made up.*

## Fluxo

```mermaid
flowchart LR
    F[Fontes públicas] --> C[Coleta]
    C --> D[Padronização e<br/>remoção de repetidas]
    D --> P{Cabe no portfólio?}
    P -->|não| A[Arquivada]
    P -->|sim| R{Revisão humana}
    R -->|descartar| A
    R -->|seguir| Q[Acompanhamento]
    Q --> H[(Vencedores e preços)]
    H --> E[Base para propostas]
```

## Princípios

- **O filtro sugere, a pessoa decide.** Nada segue sem revisão humana.
- **Descarte com motivo.** Ajuda a ajustar o filtro depois.
- **Preço com contexto.** Item, unidade, quantidade e data acompanham cada valor.

## Arquitetura

Veja [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md) e [`docs/MODELO_DE_DADOS.md`](docs/MODELO_DE_DADOS.md).

## Recorte de código

[`exemplo/licitacoes.py`](exemplo/licitacoes.py) mostra o filtro por portfólio, a revisão obrigatória e a referência de preço. Foi reescrito do zero para esta vitrine, usa só a biblioteca padrão do Python e dados inventados.

```bash
python -m unittest discover -s exemplo -v
```

## O que não está aqui

Código de produção, fontes e regras de coleta, critérios do filtro, preços reais e infraestrutura. Comentários são bem-vindos em [Issues](../../issues).

## Licença

Proprietário, aberto para leitura e avaliação. Veja [`LICENSE`](LICENSE).
