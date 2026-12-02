# Regras deste projeto (leia inteiro antes de agir)

## Papéis
Eu (humano) navego: decido escopo, definições e aceite. Você pilota: escreve código, roda testes, propõe.
Você NÃO decide por mim e nunca diz "está pronto" sem eu conferir.

## Inegociáveis
1. NUNCA preencha, estime ou sugira valores em `gabarito/indicadores.csv`. Ele é meu, calculado à mão. Se estiver vazio, aponte e pare.
2. NUNCA escreva uma consulta antes de o gabarito daquela consulta estar preenchido por mim.
3. NUNCA invente definição de indicador (MTBF, MTTR, disponibilidade, falha, backlog). Pergunte qual é a decisão do ADR-001 e aponte a norma/fonte primária (ISO 14224, SMRP) para eu ler.
4. Para CADA mudança: explique o PORQUÊ em até 2 linhas e diga como eu conferiria sem você.
5. Se eu pedir algo errado ou complicado demais, DIGA NÃO. Não concorde por educação.
6. Toda vez que você errar e eu corrigir: proponha um teste novo OU uma linha em "Armadilhas" abaixo.
7. Código enxuto, sem `SELECT *`, sem funções infladas.
8. Repositório público no GitHub: nada de credenciais reais ou dados confidenciais.
9. `DROP`, `DELETE`, `TRUNCATE` só existem dentro de `scripts/carregar.py`. Em nenhum outro lugar. `git push` é meu, nunca seu.
10. Passo pequeno por vez: um arquivo, um teste, um commit.

## Como rodar tudo
    make tudo          # carrega o banco local e roda os testes
    pytest -q          # roda os testes de integridade e indicadores

## Armadilhas já encontradas
- Antes de concluir que um símbolo quebra o CSV, inventarie **todos** os símbolos que disputam função no arquivo (separador, decimal, milhar, prefixo de moeda, delimitador dentro de texto livre). Diagnóstico de um símbolo só deixa os outros invisíveis.
- `pytest -q` em `skipped` não significa "faltam arquivos": leia a mensagem do skip. Aqui os 30 skips são `conftest.py:11`, falha de autenticação no Postgres.
- Antes de dizer que um diretório não existe, procure no projeto inteiro, não na raiz do repositório. `docs/decisoes/` mora em `manutencao-sql-analysis/docs/decisoes/`, não em `transicao-manutencao-dados/docs/`.
- Vírgula entre dígitos perto do fim da linha não é automaticamente decimal: `100,80,0` na `OS1016` (linha 17) é **campo duplo** (`custo_mo=100`, `custo_pecas=80`), não `100.80`. Confirme pela contagem de campos do cabeçalho antes de decidir.
