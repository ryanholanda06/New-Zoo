-- Zoológico — Consultas SQL (PostgreSQL)
-- Executar uma consulta por vez no Query Tool.

-- 1. Recuperar o nome popular, o nome científico e a quantidade de animais de cada espécie, em ordem decrescente de quantidade.
SELECT e.nome_popular, e.nome_cientifico, COUNT(a.id_animal) AS quantidade_animais
FROM especie e LEFT JOIN animal a ON e.id_especie = a.id_especie
GROUP BY e.id_especie, e.nome_popular, e.nome_cientifico
ORDER BY quantidade_animais DESC;

-- 2. Recuperar o nome das atrações avaliadas, a média das notas e a quantidade de avaliações com nota, em ordem decrescente de média.
SELECT a.nome_atracao, AVG(v.nota) AS nota_media, COUNT(v.nota) AS quantidade_avaliacoes
FROM atracao a INNER JOIN avaliacao v ON a.id_atracao = v.id_atracao
GROUP BY a.id_atracao, a.nome_atracao
ORDER BY nota_media DESC, quantidade_avaliacoes DESC;

-- 3. Recuperar a capacidade máxima, a quantidade de animais e a capacidade restante de cada recinto.
SELECT r.nome, r.capacidade_maxima, COUNT(a.id_animal) AS quantidade_animais,
       r.capacidade_maxima - COUNT(a.id_animal) AS capacidade_restante
FROM recinto r LEFT JOIN animal a ON r.id_recinto = a.id_recinto
GROUP BY r.id_recinto, r.nome, r.capacidade_maxima
ORDER BY capacidade_restante ASC;

-- 4. Recuperar a quantidade e o faturamento dos ingressos pagos por tipo.
SELECT tipo, COUNT(*) AS quantidade, SUM(preco) AS faturamento
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY tipo ORDER BY faturamento DESC;

-- 4.1. Recuperar a quantidade total de ingressos pagos e o faturamento total.
SELECT COUNT(*) AS quantidade_total, SUM(preco) AS faturamento_total
FROM ingresso WHERE status_compra = 'Pago';

-- 5. Recuperar o nome de cada veterinário e a quantidade de atendimentos dos quais participou.
SELECT p.nome, COUNT(r.id_atendimento) AS quantidade_atendimentos
FROM veterinario v INNER JOIN pessoa p ON v.cpf = p.cpf
LEFT JOIN realiza_atendimento r ON v.cpf = r.cpf_veterinario
GROUP BY v.cpf, p.nome ORDER BY quantidade_atendimentos DESC;

-- 6. Recuperar os visitantes que compraram mais de dois ingressos pagos e suas quantidades.
SELECT p.nome, COUNT(i.id_ingresso) AS quantidade_ingressos
FROM pessoa p INNER JOIN visitante v ON p.cpf = v.cpf
INNER JOIN ingresso i ON v.cpf = i.cpf_visitante
WHERE i.status_compra = 'Pago'
GROUP BY p.cpf, p.nome HAVING COUNT(i.id_ingresso) > 2
ORDER BY quantidade_ingressos DESC;

-- 7. Recuperar o ano, o mês, a quantidade de ingressos pagos e o faturamento correspondente.
SELECT EXTRACT(YEAR FROM data_compra) AS ano, EXTRACT(MONTH FROM data_compra) AS mes,
       COUNT(*) AS quantidade_ingressos, SUM(preco) AS faturamento
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY ano, mes ORDER BY ano, mes;

-- 8. Recuperar as atrações cuja média das avaliações seja igual ou superior a quatro.
SELECT a.nome_atracao, AVG(v.nota) AS nota_media
FROM atracao a INNER JOIN avaliacao v ON a.id_atracao = v.id_atracao
GROUP BY a.id_atracao, a.nome_atracao HAVING AVG(v.nota) >= 4
ORDER BY nota_media DESC;

-- 9. Recuperar os visitantes cujo gasto total com ingressos pagos supera a média dos gastos totais dos compradores.
SELECT p.nome, SUM(i.preco) AS valor_gasto
FROM pessoa p INNER JOIN visitante v ON p.cpf = v.cpf
INNER JOIN ingresso i ON v.cpf = i.cpf_visitante
WHERE i.status_compra = 'Pago'
GROUP BY p.cpf, p.nome
HAVING SUM(i.preco) > (
    SELECT AVG(total) FROM (
        SELECT SUM(preco) AS total FROM ingresso
        WHERE status_compra = 'Pago' GROUP BY cpf_visitante
    ) AS gastos
)
ORDER BY valor_gasto DESC;

-- 10. Recuperar a identificação de cada animal, os nomes popular e científico da espécie e o nome do recinto.
SELECT a.id_animal, e.nome_popular, e.nome_cientifico, r.nome AS nome_recinto
FROM animal a INNER JOIN especie e ON a.id_especie = e.id_especie
INNER JOIN recinto r ON a.id_recinto = r.id_recinto
ORDER BY e.nome_popular, a.id_animal;

-- 11. Recuperar os veterinários cuja quantidade de participações em atendimentos supera a média dos veterinários.
SELECT p.nome, COUNT(r.id_atendimento) AS quantidade
FROM veterinario v INNER JOIN pessoa p ON v.cpf = p.cpf
LEFT JOIN realiza_atendimento r ON v.cpf = r.cpf_veterinario
GROUP BY v.cpf, p.nome
HAVING COUNT(r.id_atendimento) > (
    SELECT AVG(total) FROM (
        SELECT COUNT(r2.id_atendimento) AS total FROM veterinario v2
        LEFT JOIN realiza_atendimento r2 ON v2.cpf = r2.cpf_veterinario
        GROUP BY v2.cpf
    ) AS atendimentos
)
ORDER BY quantidade DESC;

-- 12. Recuperar os recintos que possuem pelo menos metade de sua capacidade ocupada.
SELECT r.nome, r.capacidade_maxima, COUNT(a.id_animal) AS quantidade_animais,
       100.0 * COUNT(a.id_animal) / r.capacidade_maxima AS percentual_ocupacao
FROM recinto r LEFT JOIN animal a ON r.id_recinto = a.id_recinto
GROUP BY r.id_recinto, r.nome, r.capacidade_maxima
HAVING COUNT(a.id_animal) >= r.capacidade_maxima * 0.5
ORDER BY percentual_ocupacao DESC;

-- 13. Recuperar o nome e o e-mail dos visitantes que nunca avaliaram uma atração.
SELECT p.nome, v.email
FROM visitante v INNER JOIN pessoa p ON v.cpf = p.cpf
WHERE NOT EXISTS (
    SELECT * FROM avaliacao a WHERE a.cpf_visitante = v.cpf
)
ORDER BY p.nome;

-- 14. Recuperar as datas de visita e a quantidade de visitantes distintos com ingressos pagos para cada data.
SELECT data_visita, COUNT(DISTINCT cpf_visitante) AS quantidade_visitantes
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY data_visita ORDER BY quantidade_visitantes DESC, data_visita;

-- 15. Recuperar os nomes dos funcionários especializados em biologia ou medicina veterinária e suas especializações.
SELECT p.nome, 'Biologo' AS especializacao
FROM pessoa p INNER JOIN biologo b ON p.cpf = b.cpf
UNION
SELECT p.nome, 'Veterinario' AS especializacao
FROM pessoa p INNER JOIN veterinario v ON p.cpf = v.cpf
ORDER BY nome;
