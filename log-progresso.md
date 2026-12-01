# Log de Progresso — Transição para Dados/IA

## Registro Geral
- **Semana:** 1/18 (Mês 1)
- **Status:** Semana 1 em andamento (Tarefa 1.1 concluída; Tarefa 1.2 em WIP).
- **Horas acumuladas:** 4.5h (Semana 1: 4.5h / meta: 12h-14h)
- **Gabarito:** 0/18 linhas preenchidas.
- **Testes (verificado em 01/12):** `4 passed, 30 skipped` — os skips vêm de `conftest.py:11` (`password authentication failed for user "postgres"`), não de ausência de CSV.
- **CI:** `ci.yml` versionado em `manutencao-sql-analysis/.github/workflows/`; nenhuma execução no GitHub (`gh run list` vazio) — caminho fora da raiz.
- **Próximo passo:** escrever `docs/decisoes/ADR-001-definicoes.md` (regra de linha não conforme + destino do rejeitado) antes de voltar ao código da 1.2.

## Sessão: 2026-12-01 (3h)
- **Horas por balde:** revisão 2h (desenho do tratamento de linha não conforme e discussão de RFC 4180); leitura/uso+doc 1h (saída do script, contagem de campos do bruto, versões do ADR). Construção: 0h.
- **Tarefas concluídas:** nenhuma. T1, T2 e T3 do bloco do dia seguem abertas.
- **Tarefas não concluídas:** T1 (testes que reprovam), T2 (tratamento da `OS1003` + gravação em `dados/processados/`), T3 (limpeza + commit). `tests/` e `scripts/` intocados hoje.
- **Estado verificado:** `pytest -q` no `.venv` de `manutencao-sql-analysis/` → `4 passed, 30 skipped`; `git status` limpo exceto `docs/trilha.md` e este log.
- **ADR:** nenhuma decisão fechada. `docs/decisoes/` não existe; o texto do ADR existe só na conversa e, na última versão, ainda contém (a) passo de "correção conforme RFC 4180" sobre linha já malformada e (b) união ao processado por append.
- **Erros do agente (corrigidos nesta sessão):**
  - Linha do Registro Geral atribuía os 30 skips a "ausência dos CSVs em `dados/processados/`". Causa real: `conftest.py:11`, `password authentication failed for user "postgres"`. Teste vence log.
  - Análise do arquivo bruto tratou só a vírgula como símbolo conflitante, e ignorou `.` (milhar), `;` (dentro de `obs_sintoma`) e `R$` (prefixo). Corrigido pelo aluno.
- **CI:** `ci.yml` está versionado, mas em `manutencao-sql-analysis/.github/workflows/`, e `gh run list` não retorna nenhuma execução. GitHub só lê `.github/workflows` na raiz do repositório — o workflow nunca vai disparar nesse caminho.
- **Custo de API:** não medido.
- **Próximo passo (um, pequeno):** escrever `docs/decisoes/ADR-001-definicoes.md` com a regra de linha não conforme e o destino do rejeitado.

---

## Fechamento da sessão 2026-11-30 (registrado em 2026-12-01)
- **Horas:** 2,5h (confirmado pelo aluno).
- **Tarefas concluídas:** nenhuma. Tarefa 1.2 permanece em andamento.
- **Estado verificado da Tarefa 1.2:**
  - `MAPA_TAGS`, `limpar_data` e `limpar_moeda` implementados em `scripts/sanitizar_cmms.py`.
  - Retorno de campo monetário vazio já corrigido para `""` (ausência ≠ zero).
  - Laço de normalização aplicado a tags, datas e custos; **a saída ainda não é gravada** em `dados/processados/`.
- **Pendências:**
  - [ ] Tratar a linha `OS1003` (vírgula de `R$ 1.200,00` sem aspas desloca colunas).
  - [ ] Remover sobras de depuração do script (comentários e `print` de linha 0).
  - [ ] Persistir os CSVs limpos em `dados/processados/` e fechar 1.4.
  - [ ] Tarefa 1.3: testes de sanitização (hoje só existem os 4 que passam, 30 em skip).
- **Interrupção:** teto de tokens da ferramenta anterior; dia fechado no dia seguinte.
- **Portões:** nenhum portão atingido em 1.2 (pytest ainda em skip; explicação do porquê não prestada).

---

## Sessão: 2026-11-30 (2.5h)
- **Tarefas Concluídas:**
  - Nenhuma tarefa fechada por completo (bloco dedicado à construção guiada e revisão adversarial da Tarefa 1.2).
- **Avanço em Tarefa 1.2 (WIP):**
  - Implementado o laço `for linha in linhas:` em `manutencao-sql-analysis/scripts/sanitizar_cmms.py` aplicando `MAPA_TAGS`, `limpar_data` e `limpar_moeda`.
  - Validada a transformação inicial na linha 0 (`OS1001`).
- **Tarefas Pendentes da Semana 1:**
  - [ ] Tarefa 1.2 (em andamento): corrigir retorno de campo vazio em `limpar_moeda` (`""` em vez de `"0.00"`), resolver deslocamento de coluna na `OS1003` e gravar saída limpa.
  - [ ] Tarefa 1.3: Criação/expansão de testes automatizados em `tests/test_sanitizacao.py`.
  - [ ] Tarefa 1.4: Geração dos CSVs processados em `dados/processados/`.
- **Decisões Técnicas & Erratas Encontradas:**
  - **Errata/Bug na OS1003 (`export_cmms_bruto.csv:4`):** Valor `R$ 1.200,00` exportado sem aspas em CSV separado por vírgula gera 10 vírgulas (11 campos), deslocando `custo_pecas`/`custo_serv` e transformando `1.200` em `1.20`.
  - **Bug em `limpar_moeda()` (`sanitizar_cmms.py:35`):** Retorno `"0.00"` para strings vazias (`OS1005`) viola a regra de negócio *ausência ≠ zero*; definido que deve retornar `""` (`NULL`).
  - **Estratégia definida:** Filtrar atuação pelo número excedente de vírgulas (`> 9`) e prefixo `R$` para não corromper linhas válidas com valores consecutivos como `100,80` (linha 17).
- **Próximo passo:** Escolher entre pré-tratamento via regex (`Option A`) ou `csv.reader` posicional (`Option B`) para a `OS1003`, aplicar o `return ""` em `limpar_moeda` e persistir os arquivos em `dados/processados/`.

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
