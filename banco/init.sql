CREATE DATABASE connectedu;

USE connectedu;

CREATE TABLE aluno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    turma VARCHAR(10),
    escola VARCHAR(100)
);

INSERT INTO aluno (nome, turma, escola) VALUES
('Lara Maria', '6A', 'Joaquim Libério'),
('João Pedro', '6B', 'Joaquim Libério'),
('Ana Clara', '7A', 'Joaquim Libério');