# ADR-001 — Definições de indicadores (recorte jan–mar/2026)
Status: EM ABERTO · Decisor: Aluno · Data: ____

Para cada item: Decisão / Fonte primária (norma ISO 14224, manual, SMRP) / Consequência no gabarito. Proibido: "o chatbot disse".

D1. O que conta como FALHA?
    Caso: OS1004 tem DUAS falhas (F03 mecânica, F04 elétrica) na mesma intervenção.
    Caso: OS1008 é corretiva CANCELADA com falha F07 (alarme sem falha funcional confirmada).
    → denominador do MTBF é nº de falhas ou nº de OS corretivas? Cancelada entra?
    Decisão: ____  Fonte: ____  Efeito: ____

D2. MTTR usa quais OS?
    Caso: OS1005 (Aberta) e OS1012 (Em Execução) não têm fechamento.
    Caso: OS1003 levou 54 h, mas ~48 h foram espera de peça.
    → isso é tempo de reparo ou tempo de indisponibilidade? O que o painel vai dizer?
    Decisão: ____  Fonte: ____  Efeito: ____

D3. Equipamento sem falha no período (T-401, 2160 h).
    → MTBF = NULL, ∞, ou "≥ 2160 h"? Proibido: 0.
    Decisão: ____  Fonte: ____  Efeito: ____

D4. Comparabilidade.
    Caso: B-102 é reserva (100 h operadas). V-501 entrou em 05/03 (só março tem registro).
    → entram no mesmo ranking de MTBF? Com que aviso?
    Decisão: ____  Fonte: ____  Efeito: ____

D5. Ausência ≠ zero.
    Caso: OS1014 concluída SEM linha em `custos`. E02 tem fevereiro com 0 h registradas; E06 não tem registro de jan/fev.
    → custo desconhecido vira 0 no total? mês ausente vira 0 h?
    Decisão: ____  Fonte: ____  Efeito: ____

D6. De onde vêm as horas de operação?
    Caso: B-101 tem 700 h em janeiro, mas calendário (744) menos paradas de OS (16) = 728.
    → por que uso o registro mensal e não o calendário menos OS? O que isso implica?
    Decisão: ____  Fonte: ____  Efeito: ____

D7. Falha ≠ parada.
    Caso: OS1005 — vazamento com equipamento operando com restrição.
    → como isso afeta disponibilidade vs. taxa de falhas?
    Decisão: ____  Fonte: ____  Efeito: ____
