# Log de Progresso — Transição para Dados/IA

## Registro Geral
- **Semana:** 1/18 (Mês 1)
- **Status:** Semana 1 em andamento (Tarefa 1.1 concluída).
- **Horas acumuladas:** 2h (Semana 1: 2h / meta: 12h-14h)
- **Gabarito:** 0/18 linhas preenchidas.
- **CI:** Pendente de inicialização no GitHub.
- **Próximo passo:** Implementar `scripts/sanitizar_cmms.py` para normalização de tags e datas ISO (Tarefa 1.2).

---

## Sessão: 2026-11-27 (2h)
- **Tarefas Concluídas:**
  - [x] Tarefa 1.1: Inspeção técnica do `export_cmms_bruto.csv` e elaboração do catálogo de anomalias em `manutencao-sql-analysis/docs/anomalias_cmms.md`.
- **Tarefas Pendentes da Semana 1:**
  - [ ] Tarefa 1.2: Implementação de `scripts/sanitizar_cmms.py`.
  - [ ] Tarefa 1.3: Criação de testes automatizados em `tests/test_sanitizacao.py`.
  - [ ] Tarefa 1.4: Geração dos CSVs processados em `dados/processados/`.
- **Decisões Técnicas & Governança:**
  - Padronização de custos para tipos numéricos puros (`NUMERIC(12,2)`), abandonando a representação textual regional (`R$`, vírgulas).
  - Reconhecimento da ausência de taxonomia ISO 14224 no dado bruto como limitação estrutural do CMMS (`obs_sintoma` em texto livre).
  - Alinhamento da relação relacional 1:N entre ordens de serviço e falhas para preservação da integridade do denominador de MTBF.
  - Distinção semântica entre `NULL` (desconhecido/não lançado) e `0` para não contaminar médias financeiras (`AVG`).
