-- Recorte simulado jan-mar/2026. Nada aqui toca sistema real.
CREATE TABLE IF NOT EXISTS equipamentos (
  id TEXT PRIMARY KEY,
  tag TEXT UNIQUE NOT NULL,
  descricao TEXT,
  area TEXT NOT NULL,
  criticidade TEXT CHECK (criticidade IN ('A','B','C')),
  regime TEXT CHECK (regime IN ('24x7','16h_util')),
  inicio_operacao DATE
);

CREATE TABLE IF NOT EXISTS ordens_servico (
  os TEXT PRIMARY KEY,
  data_abertura TIMESTAMP NOT NULL,
  data_fechamento TIMESTAMP,
  equipamento TEXT NOT NULL REFERENCES equipamentos(id),
  tipo TEXT CHECK (tipo IN ('Preventiva','Corretiva')),
  status TEXT CHECK (status IN ('Aberta','Em Execucao','Concluida','Cancelada')),
  observacao TEXT,
  CHECK (status <> 'Concluida' OR data_fechamento IS NOT NULL),
  CHECK (data_fechamento IS NULL OR data_fechamento >= data_abertura)
);

-- Sem UNIQUE em os: uma intervenção pode registrar mais de uma falha (ver ADR-001 D1).
CREATE TABLE IF NOT EXISTS falhas (
  id TEXT PRIMARY KEY,
  os TEXT NOT NULL REFERENCES ordens_servico(os),
  data_falha TIMESTAMP NOT NULL,
  categoria TEXT NOT NULL,
  descricao TEXT,
  impacto TEXT
);

CREATE TABLE IF NOT EXISTS custos (
  os TEXT PRIMARY KEY REFERENCES ordens_servico(os),
  mao_obra NUMERIC(12,2) NOT NULL DEFAULT 0,
  pecas NUMERIC(12,2) NOT NULL DEFAULT 0,
  servicos NUMERIC(12,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS registro_operacao (
  equipamento TEXT REFERENCES equipamentos(id),
  mes_referencia DATE,
  horas_operacao NUMERIC(10,2) NOT NULL CHECK (horas_operacao >= 0),
  PRIMARY KEY (equipamento, mes_referencia)
);
