# Trilha de Estudos Diária — Transição Manutenção → Dados/IA

## Mês 1 — Engenharia de Dados & SQL de Manutenção

### Semana 1: Sanitização e Engenharia de Dados (CMMS)
- [x] **Tarefa 1.1**: Inspeção do arquivo bruto `dados/brutos/export_cmms_bruto.csv`. Listar todas as anomalias (datas misturadas, tags despadronizadas, custos com caracteres de moeda e valores nulos).
- [ ] **Tarefa 1.2**: Implementar `scripts/sanitizar_cmms.py` para normalizar tags (`B101` -> `B-101`) e converter datas para formato ISO `YYYY-MM-DD HH:MM`.
- [ ] **Tarefa 1.3**: Escrever `tests/test_sanitizacao.py` e garantir 100% de aprovação na limpeza.
- [ ] **Tarefa 1.4**: Gerar os CSVs limpos na pasta `dados/processados/`.

### Semana 2: Modelagem Relacional & Carga PostgreSQL
- [ ] **Tarefa 2.1**: Estudo de modelagem relacional: tipos de dados, chaves primárias e estrangeiras.
- [ ] **Tarefa 2.2**: Criar `sql/schema.sql` com constraints e checks.
- [ ] **Tarefa 2.3**: Criar e validar `scripts/carregar.py` (carga dos dados processados via COPY).
- [ ] **Tarefa 2.4**: Rodar `tests/test_integridade.py` para validar armadilhas do dataset.

### Semana 3: Oráculo Humano & Indicadores Fundamentais
- [ ] **Tarefa 3.1**: Decidir pontos D1, D2, D3 no `ADR-001-definicoes.md` com base na ISO 14224 / SMRP.
- [ ] **Tarefa 3.2**: Calcular à mão no papel as métricas de MTBF, MTTR e Disponibilidade e preencher `gabarito/indicadores.csv` com a memória de cálculo.
- [ ] **Tarefa 3.3**: Escrever consultas SQL `mtbf.sql`, `mttr.sql`, `disponibilidade.sql` até passar em `tests/test_indicadores.py`.

### Semana 4: Análises de Custos e Backlog + CI
- [ ] **Tarefa 4.1**: Resolver D4, D5, D6, D7 no ADR-001.
- [ ] **Tarefa 4.2**: Preencher gabarito de custos e backlog.
- [ ] **Tarefa 4.3**: Escrever queries de custos (garantindo que o JOIN não duplica linhas por fan-out).
- [ ] **Tarefa 4.4**: Configurar e validar GitHub Actions (`ci.yml`) rodando 100% verde no repositório público.

### Semana 5: Buffer Week & Revisão Pública
- [ ] **Tarefa 5.1**: Elaborar README técnico completo com erratas e memória de cálculo.
- [ ] **Tarefa 5.2**: Prova sem IA (45 min): escrever um JOIN de 3 tabelas e explicar o plano de execução (EXPLAIN).

---

## Bloco do dia — 2026-12-01 (3h) — Semana 1
Ordem TDD: o oráculo da 1.2 nasce antes do conserto.

- [ ] **T1 (30 min)** Dois testes novos em `tests/test_sanitizacao.py`: (a) toda linha lida tem a mesma contagem de campos do cabeçalho; (b) campo monetário vazio não vira `0`.
- [ ] **T2 (1h30)** Fechar 1.2: tratar a `OS1003` e gravar as 5 saídas em `dados/processados/` pelo script. Verde = T1 passando.
- [ ] **T3 (1h)** Remover sobras de depuração, rodar `pytest tests/test_sanitizacao.py` (não a suíte inteira), commit e linha no `log-progresso.md`.

**Fecho de 2026-12-01:** T1, T2 e T3 não iniciadas — nenhum arquivo em `tests/` ou `scripts/` mudou. Antes do código, falta o `ADR-002-linha-nao-conforme.md` em `manutencao-sql-analysis/docs/decisoes/`.

---

## Bloco do dia — 2026-12-02 (3h) — Semana 1
Regra antes do código: a decisão vira arquivo antes de a linha virar teste.

- [ ] **T1 (40 min) — à mão, no papel.** Reconstruir a linha `OS1003` do bruto campo por campo e escrever **em uma frase** o critério que decide onde termina um campo. Objetivo: saber onde o dado se perdeu, não só que se perdeu. À mão: imprimir a linha crua, marcar cada vírgula e dizer a qual coluna ela pertence. Oráculo: a frase funciona para a linha 4 **e** para a linha 17 sem citar número de coluna nem "posição 8". NÃO fazer: escrever a regra olhando só as 15 linhas do arquivo — ajuste ao dataset não é regra de formato. Tempo: 40 min.
- [ ] **T2 (40 min) — ADR-002.** Escrever `manutencao-sql-analysis/docs/decisoes/ADR-002-linha-nao-conforme.md` com: critério de linha aceitável, destino do rejeitado (caminho + conteúdo), o que acontece com o registro rejeitado no consolidado, e por que processados é regenerado e não acrescentado. Objetivo: a decisão existir fora da conversa. À mão: escrever o arquivo inteiro; o ADR-001 fica intocado. Oráculo: o arquivo existe, tem o critério da T1 e responde às quatro perguntas. NÃO fazer: descrever "correção conforme RFC 4180" como etapa automática — a RFC define formato, não escritor de conserto. Tempo: 40 min.
- [ ] **T3 (1h40) — oráculo antes do código.** Dois testes que hoje reprovam em `tests/test_sanitizacao.py` (contagem de campos pela **mesma** função de leitura do script; campo monetário vazio não vira zero), depois o tratamento da `OS1003` e a gravação das 5 saídas pelo script, e por fim commit. Objetivo: a 1.2 fechar com prova, não com inspeção ocular. À mão: escrever os testes, ver vermelho, só então mexer no script. Oráculo: `pytest tests/test_sanitizacao.py` vermelho antes, verde depois; `dados/processados/` gerado pelo script; árvore limpa com commit. NÃO fazer: afrouxar o teste para passar, nem "consertar até dar 10" sem recusar a linha que não sabe remontar. Tempo: 1h40.

**Regra do bloco:** se a T1 não produzir a frase, a T2 não começa. ADR com critério vazio é pior que ADR ausente.

**Fecho de 2026-12-02 (3h):** T1 passou no **portão 1** — o critério "a vírgula encerra o campo, a menos que o campo esteja entre aspas" acerta as linhas 4 (11 campos) e 17 (10 campos) sem citar posição de coluna. T1 segue `[ ]` porque o **portão 2** (duas perguntas de "por quê") não foi respondido. T2 não iniciada: `ADR-002` não existe. T3 não iniciada: `pytest -q` = `4 passed, 30 skipped`, `tests/` intocado, `dados/processados/` ainda de 27/11. Único avanço em código: `corrigir_linha_quebrada` está definida **e chamada** (dentro do `for`, antes de `limpar_moeda`), roda com `exit=0`, mas não grava arquivo nenhum.
