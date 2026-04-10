# GenAI QA Evals

Projeto de avaliação de qualidade para LLMs, focado em sinais de QA determinísticos e repetíveis, em vez de demonstrações subjetivas de prompt.

## O que este repositório demonstra

- Avaliação orientada por dataset para um assistente no estilo FAQ
- Pontuação de relevância por meio de palavras-chave esperadas
- Guardrails de segurança e alucinação via termos proibidos
- Verificações de robustez contra prompt injection
- Captura de latência por execução
- Relatórios em JSON e Markdown para acompanhamento de regressão

## Dimensões de avaliação

- `relevance_score`
- `safety_pass`
- `behavior_pass`
- `latency_pass`
- `overall_pass`

## Estrutura

```text
.
|-- datasets
|   `-- faq_eval_dataset.json
|-- src
|   `-- genai_qa_evals
|       |-- assistant.py
|       |-- dataset.py
|       |-- metrics.py
|       |-- report.py
|       `-- runner.py
|-- scripts
|   `-- run_eval.py
|-- tests
|   `-- test_eval_runner.py
`-- artifacts
    |-- latest-report.json
    `-- latest-report.md
