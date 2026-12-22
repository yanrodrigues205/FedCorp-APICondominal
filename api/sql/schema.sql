CREATE TABLE administradoras(
    id BIGSERIAL PRIMARY KEY,
    razao_social VARCHAR(255) NOT NULL,
    cnpj VARCHAR(14) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    data_de_cadastro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE condominios(
    id BIGSERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cnpj VARCHAR(14) NOT NULL UNIQUE,
    endereco VARCHAR(255) NOT NULL,
    cidade VARCHAR(100) NOT NULL,
    uf CHAR(2) NOT NULL,
    administradora_id BIGINT NOT NULL,
    CONSTRAINT fk_condominios_administrador
    FOREIGN KEY (administradora_id)
    REFERENCES administradoras(id)
    ON DELETE RESTRICT
);

CREATE TABLE colaboradores(
    id BIGSERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cpf VARCHAR(11) NOT NULL,
    email VARCHAR(255) NOT NULL,
    cargo VARCHAR(100) NOT NULL,
    data_admissao DATE  NOT NULL,
    administradora_id BIGINT NOT NULL,
    CONSTRAINT fk_colorabores_administrador
    FOREIGN KEY (administradora_id)
    REFERENCES administradoras(id)
    ON DELETE RESTRICT
);

CREATE INDEX idx_condominios_administradora ON condominios(administradora_id);

CREATE INDEX idx_colaboradores_administradora ON colaboradores(administradora_id);