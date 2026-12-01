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

**Fecho de 2026-12-01:** T1, T2 e T3 não iniciadas — nenhum arquivo em `tests/` ou `scripts/` mudou. Antes do código, falta o ADR em `docs/decisoes/`.
