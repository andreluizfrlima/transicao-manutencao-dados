# Plano de Transição para Dados e IA Aplicada à Manutenção Industrial
**Versão 3.1 — Resiliente e Orientado a Dados Reais de Manutenção (Método Akita)**

## 1. O Contrato do Plano (As 8 Regras)
1. **Só delegue o que você consegue avaliar:** Se não sabe conferir o resultado, a tarefa não sai da sua mão.
2. **Tente sozinho antes de perguntar:** 30 minutos de esforço individual. Depois peça pista conceitual, nunca código pronto.
3. **Explicação ativa:** Para tudo que o agente sugerir, explique o "porquê". Se não souber explicar sem o agente, você não aprendeu.
4. **Problema e oráculo reais:** Nada de datasets artificiais perfeitos de curso. O dado tem sujeira de fábrica e o oráculo é seu (cálculo manual, normas ISO 14224 / SMRP).
5. **Teste antes do código (TDD & CI):** O gabarito é feito à mão antes da query; os testes rodam no GitHub Actions desde o primeiro commit.
6. **Passos curtos:** Uma tarefa, um teste, uma conferência, um commit.
7. **Fonte primária acima de resumo:** Consulte documentação oficial e normas técnicas.
8. **Decisão e erro são seus:** O repositório no GitHub é público; erratas e decisões técnicas (ADRs) são documentadas publicamente.

---

## 2. Carga Horária Resiliente (Modelo Base + Expansão)
- **Carga Núcleo (12h a 14h/semana — Inegociável):**
  - 4h: Fundamento sem IA (leitura de docs, normas e cálculo em papel).
  - 6h: Construção técnica com piloto e oráculo.
  - 2h a 4h: Revisão adversarial, testes e commits.
- **Carga Expansão (6h a 8h/semana — Opcional se a rotina na fábrica permitir):**
  - Aprofundamento, documentação estendida, refatoração e interação com a comunidade do GitHub.
- **Protocolo de Parada/Crise na Fábrica:**
  - Em semanas de emergência ou turnos extras, o ritmo cai para **30 min/dia** (leitura de fundamentos ou revisão de código).
- **Buffer Weeks:** 18 semanas totais (com 1 semana de respiro e consolidação a cada 4 semanas de entrega).

---

## 3. Roadmap de 18 Semanas (4 Módulos)

### Mês 1 (Semanas 1 a 5) — Engenharia de Dados & SQL de Manutenção
* **Semana 1 (ETL & Dados Sujos):** Criação do pipeline de sanitização (`scripts/sanitizar_cmms.py`). Trata tags despadronizadas (`B101` vs `B-101`), datas truncadas, valores monetários em texto e sintomas livres. Testes de integridade em `test_sanitizacao.py`.
* **Semana 2 (Modelagem & Carga):** Banco PostgreSQL local, integridade referencial, `sql/schema.sql` e carga idempotente com `carregar.py`.
* **Semana 3 (Oráculo & Métricas Críticas):** Resolução do ADR-001 (D1 a D7). Preenchimento manual do gabarito (`indicadores.csv`). Implementação das queries de MTBF, MTTR e Disponibilidade.
* **Semana 4 (Consultas Avançadas & CI):** Queries de custos (prevenindo fan-out por JOIN), backlog e Pareto de falhas. CI verde no GitHub Actions.
* **Semana 5 (Buffer Week / Comunidade):** Revisão de documentação, abertura para issues públicas da comunidade no GitHub e consolidação.

### Mês 2 (Semanas 6 a 9) — Dashboard Power BI Validado por Testes
* Star schema no Power BI, DAX com contexto de filtro correto (CALCULATE sem mistério).
* Teste de paridade: exportação dos dados do visual comparada com tolerância zero contra as queries SQL do Mês 1.
* Semana 9: Buffer week + gravação de demo técnica / GIF para o README público.

### Mês 3 (Semanas 10 a 14) — Assistente de Procedimentos (RAG como Hipótese)
* Comparativo prático documentado num ADR: (a) Busca Léxica/BM25 vs. (b) Janela de contexto longo vs. (c) RAG vetorial com embeddings. Medição de acurácia, latência e custo.
* Teste de robustez a injeção de prompt em PDFs técnicos e recusa estrita de perguntas fora de escopo.
* Semana 14: Buffer week.

### Mês 4 (Semanas 15 a 18) — Classificador de Falhas (Agente com Supervisão Humana)
* Classificação automática de categoria e criticidade com baseline simples (regras de regex) vs. LLM.
* Saída 100% estruturada em JSON validada por schema.
* Agente atua apenas como sugestão — aprovação humana obrigatória (zero escrita autônoma em sistemas de fábrica).
* Semana 18: Fechamento do portfólio público, publicação da errata final e conclusão do ciclo.
