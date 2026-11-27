CREATE TABLE pessoa (
  cpf                       CHAR(11),
  nome                      VARCHAR(100),
  telefone                  VARCHAR(20),
  data_nascimento           DATE,
  CONSTRAINT pk_pessoa PRIMARY KEY (cpf)
);

CREATE TABLE visitante (
  cpf                       CHAR(11),
  email                     VARCHAR(120),
  data_cadastro             DATE,
  CONSTRAINT pk_visitante PRIMARY KEY (cpf),
  CONSTRAINT fk_visitante_cpf FOREIGN KEY (cpf) REFERENCES pessoa (cpf)
);

CREATE TABLE funcionario (
  cpf                       CHAR(11),
  matricula                 VARCHAR(20),
  cargo                     VARCHAR(50),
  carga_horaria             INT,
  data_admissao             DATE,
  salario                   NUMERIC(10,2),
  CONSTRAINT pk_funcionario PRIMARY KEY (cpf),
  CONSTRAINT fk_funcionario_cpf FOREIGN KEY (cpf) REFERENCES pessoa (cpf)
);

CREATE TABLE biologo (
  cpf                       CHAR(11),
  crbio                     VARCHAR(20),
  CONSTRAINT pk_biologo PRIMARY KEY (cpf),
  CONSTRAINT fk_biologo_cpf FOREIGN KEY (cpf) REFERENCES funcionario (cpf)
);

CREATE TABLE veterinario (
  cpf                       CHAR(11),
  crmv                      VARCHAR(20),
  CONSTRAINT pk_veterinario PRIMARY KEY (cpf),
  CONSTRAINT fk_veterinario_cpf FOREIGN KEY (cpf) REFERENCES funcionario (cpf)
);

CREATE TABLE ingresso (
  id_ingresso               SERIAL,
  preco                     NUMERIC(10,2),
  tipo                      VARCHAR(50),
  status                    VARCHAR(30),
  data_visita               DATE,
  data_compra               DATE,
  status_compra             VARCHAR(30),
  cpf_visitante             CHAR(11) NOT NULL,
  CONSTRAINT pk_ingresso PRIMARY KEY (id_ingresso),
  CONSTRAINT fk_ingresso_cpf_visitante FOREIGN KEY (cpf_visitante) REFERENCES visitante (cpf)
);

CREATE TABLE atracao (
  id_atracao                SERIAL,
  nome_atracao              VARCHAR(100),
  descricao                 VARCHAR(255),
  tipo                      VARCHAR(50),
  capacidade_maxima         INT,
  CONSTRAINT pk_atracao PRIMARY KEY (id_atracao)
);

CREATE TABLE avaliacao (
  cpf_visitante             CHAR(11),
  data_hora                 TIMESTAMP,
  comentario                VARCHAR(500),
  nota                      SMALLINT,
  id_atracao                INT NOT NULL,
  CONSTRAINT pk_avaliacao PRIMARY KEY (cpf_visitante, data_hora),
  CONSTRAINT fk_avaliacao_cpf_visitante FOREIGN KEY (cpf_visitante) REFERENCES visitante (cpf),
  CONSTRAINT fk_avaliacao_id_atracao FOREIGN KEY (id_atracao) REFERENCES atracao (id_atracao)
);

CREATE TABLE recinto (
  id_recinto                SERIAL,
  nome                      VARCHAR(100),
  tamanho_m2                NUMERIC(10,2),
  tipo_habitat              VARCHAR(50),
  capacidade_maxima         INT,
  data_ultima_limpeza       DATE,
  data_ultima_manutencao    DATE,
  CONSTRAINT pk_recinto PRIMARY KEY (id_recinto)
);

CREATE TABLE atracao_recinto (
  id_atracao                INT,
  id_recinto                INT,
  CONSTRAINT pk_atracao_recinto PRIMARY KEY (id_atracao, id_recinto),
  CONSTRAINT fk_atracao_recinto_id_atracao FOREIGN KEY (id_atracao) REFERENCES atracao (id_atracao),
  CONSTRAINT fk_atracao_recinto_id_recinto FOREIGN KEY (id_recinto) REFERENCES recinto (id_recinto)
);

CREATE TABLE alocado (
  cpf_funcionario           CHAR(11),
  id_recinto                INT,
  CONSTRAINT pk_alocado PRIMARY KEY (cpf_funcionario, id_recinto),
  CONSTRAINT fk_alocado_cpf_funcionario FOREIGN KEY (cpf_funcionario) REFERENCES funcionario (cpf),
  CONSTRAINT fk_alocado_id_recinto FOREIGN KEY (id_recinto) REFERENCES recinto (id_recinto)
);

CREATE TABLE supervisiona (
  cpf_biologo               CHAR(11),
  id_recinto                INT,
  CONSTRAINT pk_supervisiona PRIMARY KEY (cpf_biologo, id_recinto),
  CONSTRAINT fk_supervisiona_cpf_biologo FOREIGN KEY (cpf_biologo) REFERENCES biologo (cpf),
  CONSTRAINT fk_supervisiona_id_recinto FOREIGN KEY (id_recinto) REFERENCES recinto (id_recinto)
);

CREATE TABLE especie (
  id_especie                SERIAL,
  nome_cientifico           VARCHAR(100),
  nome_popular              VARCHAR(100),
  CONSTRAINT pk_especie PRIMARY KEY (id_especie)
);

CREATE TABLE dieta (
  id_dieta                  SERIAL,
  descricao                 VARCHAR(255),
  tipo_alimento             VARCHAR(100),
  frequencia                VARCHAR(50),
  porcao                    VARCHAR(50),
  horario                   TIME,
  id_especie                INT NOT NULL,
  CONSTRAINT pk_dieta PRIMARY KEY (id_dieta),
  CONSTRAINT fk_dieta_id_especie FOREIGN KEY (id_especie) REFERENCES especie (id_especie)
);

CREATE TABLE animal (
  id_animal                 SERIAL,
  sexo                      CHAR(1),
  data_nascimento           DATE,
  peso                      NUMERIC(8,2),
  status_saude              VARCHAR(50),
  data_ultima_alimentacao   TIMESTAMP,
  id_recinto                INT NOT NULL,
  id_especie                INT NOT NULL,
  CONSTRAINT pk_animal PRIMARY KEY (id_animal),
  CONSTRAINT fk_animal_id_recinto FOREIGN KEY (id_recinto) REFERENCES recinto (id_recinto),
  CONSTRAINT fk_animal_id_especie FOREIGN KEY (id_especie) REFERENCES especie (id_especie)
);

CREATE TABLE atendimento_veterinario (
  id_atendimento            SERIAL,
  tipo                      VARCHAR(50),
  data_agendada             TIMESTAMP,
  data_realizada            TIMESTAMP,
  doenca_diagnosticada      VARCHAR(150),
  tratamento                VARCHAR(255),
  status                    VARCHAR(30),
  id_animal                 INT NOT NULL,
  CONSTRAINT pk_atendimento_veterinario PRIMARY KEY (id_atendimento),
  CONSTRAINT fk_atendimento_veterinario_id_animal FOREIGN KEY (id_animal) REFERENCES animal (id_animal)
);

CREATE TABLE realiza_atendimento (
  cpf_veterinario           CHAR(11),
  id_atendimento            INT,
  CONSTRAINT pk_realiza_atendimento PRIMARY KEY (cpf_veterinario, id_atendimento),
  CONSTRAINT fk_realiza_atendimento_cpf_veterinario FOREIGN KEY (cpf_veterinario) REFERENCES veterinario (cpf),
  CONSTRAINT fk_realiza_atendimento_id_atendimento FOREIGN KEY (id_atendimento) REFERENCES atendimento_veterinario (id_atendimento)
);

CREATE TABLE atividade_cronograma (
  id_atividade              SERIAL,
  data                      DATE,
  horario_inicio            TIME,
  horario_fim               TIME,
  status                    VARCHAR(30),
  id_atracao                INT NOT NULL,
  CONSTRAINT pk_atividade_cronograma PRIMARY KEY (id_atividade),
  CONSTRAINT fk_atividade_cronograma_id_atracao FOREIGN KEY (id_atracao) REFERENCES atracao (id_atracao)
);

CREATE TABLE da_acesso (
  id_ingresso               INT,
  id_atividade              INT,
  data_hora_entrada         TIMESTAMP,
  CONSTRAINT pk_da_acesso PRIMARY KEY (id_ingresso, id_atividade),
  CONSTRAINT fk_da_acesso_id_ingresso FOREIGN KEY (id_ingresso) REFERENCES ingresso (id_ingresso),
  CONSTRAINT fk_da_acesso_id_atividade FOREIGN KEY (id_atividade) REFERENCES atividade_cronograma (id_atividade)
);

