-- NOME: ANIMAIS_POR_ESPECIE
-- 1. Recuperar o nome popular, o nome científico e a quantidade de animais de cada espécie, em ordem decrescente de quantidade.

SELECT e.nome_popular, e.nome_cientifico, COUNT(a.id_animal) AS quantidade_animais
FROM especie e LEFT JOIN animal a ON e.id_especie = a.id_especie
GROUP BY e.id_especie, e.nome_popular, e.nome_cientifico
ORDER BY quantidade_animais DESC;


-- NOME: RANKING_ATRACOES
-- 2. Recuperar o nome das atrações avaliadas, a média das notas e a quantidade de avaliações com nota, em ordem decrescente de média.

SELECT a.nome_atracao, AVG(v.nota) AS nota_media, COUNT(v.nota) AS quantidade_avaliacoes
FROM atracao a INNER JOIN avaliacao v ON a.id_atracao = v.id_atracao
GROUP BY a.id_atracao, a.nome_atracao
ORDER BY nota_media DESC, quantidade_avaliacoes DESC;


-- NOME: OCUPACAO_RECINTOS
-- 3. Recuperar a capacidade máxima, a quantidade de animais e a capacidade restante de cada recinto.

SELECT r.nome, r.capacidade_maxima, COUNT(a.id_animal) AS quantidade_animais,
       r.capacidade_maxima - COUNT(a.id_animal) AS capacidade_restante
FROM recinto r LEFT JOIN animal a ON r.id_recinto = a.id_recinto
GROUP BY r.id_recinto, r.nome, r.capacidade_maxima
ORDER BY capacidade_restante ASC;


-- NOME: FATURAMENTO_POR_TIPO
-- 4. Recuperar a quantidade e o faturamento dos ingressos pagos por tipo.

SELECT tipo, COUNT(*) AS quantidade, SUM(preco) AS faturamento
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY tipo ORDER BY faturamento DESC;


-- NOME: FATURAMENTO_TOTAL
-- 4.1. Recuperar a quantidade total de ingressos pagos e o faturamento total.

SELECT COUNT(*) AS quantidade_total, SUM(preco) AS faturamento_total
FROM ingresso WHERE status_compra = 'Pago';


-- NOME: ATENDIMENTOS_POR_VETERINARIO
-- 5. Recuperar o nome de cada veterinário e a quantidade de atendimentos dos quais participou.

SELECT p.nome, COUNT(r.id_atendimento) AS quantidade_atendimentos
FROM veterinario v INNER JOIN pessoa p ON v.cpf = p.cpf
LEFT JOIN realiza_atendimento r ON v.cpf = r.cpf_veterinario
GROUP BY v.cpf, p.nome ORDER BY quantidade_atendimentos DESC;


-- NOME: VISITANTES_MAIS_INGRESSOS
-- 6. Recuperar os visitantes que compraram mais de dois ingressos pagos e suas quantidades.

SELECT p.nome, COUNT(i.id_ingresso) AS quantidade_ingressos
FROM pessoa p INNER JOIN visitante v ON p.cpf = v.cpf
INNER JOIN ingresso i ON v.cpf = i.cpf_visitante
WHERE i.status_compra = 'Pago'
GROUP BY p.cpf, p.nome HAVING COUNT(i.id_ingresso) > 2
ORDER BY quantidade_ingressos DESC;


-- NOME: FATURAMENTO_MENSAL
-- 7. Recuperar o ano, o mês, a quantidade de ingressos pagos e o faturamento correspondente.

SELECT EXTRACT(YEAR FROM data_compra) AS ano, EXTRACT(MONTH FROM data_compra) AS mes,
       COUNT(*) AS quantidade_ingressos, SUM(preco) AS faturamento
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY ano, mes ORDER BY ano, mes;


-- NOME: ATRACOES_BEM_AVALIADAS
-- 8. Recuperar as atrações cuja média das avaliações seja igual ou superior a quatro.

SELECT a.nome_atracao, AVG(v.nota) AS nota_media
FROM atracao a INNER JOIN avaliacao v ON a.id_atracao = v.id_atracao
GROUP BY a.id_atracao, a.nome_atracao HAVING AVG(v.nota) >= 4
ORDER BY nota_media DESC;


-- NOME: VISITANTES_GASTOS_ACIMA_MEDIA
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


-- NOME: ANIMAIS_RECINTOS
-- 10. Recuperar a identificação de cada animal, os nomes popular e científico da espécie e o nome do recinto.

SELECT a.id_animal, e.nome_popular, e.nome_cientifico, r.nome AS nome_recinto
FROM animal a INNER JOIN especie e ON a.id_especie = e.id_especie
INNER JOIN recinto r ON a.id_recinto = r.id_recinto
ORDER BY e.nome_popular, a.id_animal;


-- NOME: VETERINARIOS_ACIMA_MEDIA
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


-- NOME: RECINTOS_OCUPACAO_50
-- 12. Recuperar os recintos que possuem pelo menos metade de sua capacidade ocupada.

SELECT r.nome, r.capacidade_maxima, COUNT(a.id_animal) AS quantidade_animais,
       100.0 * COUNT(a.id_animal) / NULLIF(r.capacidade_maxima, 0) AS percentual_ocupacao
FROM recinto r LEFT JOIN animal a ON r.id_recinto = a.id_recinto
GROUP BY r.id_recinto, r.nome, r.capacidade_maxima
HAVING r.capacidade_maxima > 0
    AND COUNT(a.id_animal) >= r.capacidade_maxima * 0.5
ORDER BY percentual_ocupacao DESC;


-- NOME: VISITANTES_SEM_AVALIACAO
-- 13. Recuperar o nome e o e-mail dos visitantes que nunca avaliaram uma atração.

SELECT p.nome, v.email
FROM visitante v INNER JOIN pessoa p ON v.cpf = p.cpf
WHERE NOT EXISTS (
    SELECT * FROM avaliacao a WHERE a.cpf_visitante = v.cpf
)
ORDER BY p.nome;


-- NOME: FLUXO_VISITANTES
-- 14. Recuperar as datas de visita e a quantidade de visitantes distintos com ingressos pagos para cada data.

SELECT data_visita, COUNT(DISTINCT cpf_visitante) AS quantidade_visitantes
FROM ingresso WHERE status_compra = 'Pago'
GROUP BY data_visita ORDER BY quantidade_visitantes DESC, data_visita;


-- NOME: FUNCIONARIOS_ESPECIALIZADOS
-- 15. Recuperar os nomes dos funcionários especializados em biologia ou medicina veterinária e suas especializações.

SELECT p.nome, 'Biologo' AS especializacao
FROM pessoa p INNER JOIN biologo b ON p.cpf = b.cpf
UNION
SELECT p.nome, 'Veterinario' AS especializacao
FROM pessoa p INNER JOIN veterinario v ON p.cpf = v.cpf
ORDER BY nome;


-- NOME: CRONOGRAMA_VAGAS
-- 16. Consultar o cronograma de atividades e a quantidade de vagas disponíveis, com filtros opcionais por data e horário.

SELECT ac.id_atividade,
       a.nome_atracao,
       ac.data,
       ac.horario_inicio,
       ac.horario_fim,
       ac.status,
       a.capacidade_maxima,
       COUNT(i.id_ingresso) AS ingressos_vendidos,
       a.capacidade_maxima - COUNT(i.id_ingresso) AS vagas_disponiveis

FROM atividade_cronograma ac
INNER JOIN atracao a ON ac.id_atracao = a.id_atracao
LEFT JOIN da_acesso da ON ac.id_atividade = da.id_atividade
LEFT JOIN ingresso i ON da.id_ingresso = i.id_ingresso
    AND i.status_compra = 'Pago'

WHERE ac.data >= CURRENT_DATE
    AND ac.status = 'Agendada'
    AND (ac.data + ac.horario_inicio) > CURRENT_TIMESTAMP

    AND (
        %(data)s::DATE IS NULL
        OR ac.data = %(data)s::DATE
    )

    AND (
        %(horario)s::TIME IS NULL
        OR ac.horario_inicio = %(horario)s::TIME
    )

GROUP BY ac.id_atividade,
         a.nome_atracao,
         ac.data,
         ac.horario_inicio,
         ac.horario_fim,
         ac.status,
         a.capacidade_maxima

ORDER BY ac.data, ac.horario_inicio;


-- NOME: IDENTIFICAR_USUARIO
-- 17. Identificar uma pessoa e seu perfil através do CPF.

SELECT p.cpf,
       p.nome,
       f.cargo,

       CASE
           WHEN v.cpf IS NOT NULL THEN 'visitante'
           WHEN vet.cpf IS NOT NULL THEN 'veterinario'
           WHEN b.cpf IS NOT NULL THEN 'biologo'
           WHEN f.cpf IS NOT NULL THEN 'funcionario'
           ELSE NULL
       END AS perfil

FROM pessoa p
LEFT JOIN visitante v ON p.cpf = v.cpf
LEFT JOIN funcionario f ON p.cpf = f.cpf
LEFT JOIN biologo b ON p.cpf = b.cpf
LEFT JOIN veterinario vet ON p.cpf = vet.cpf

WHERE p.cpf = %s;


-- NOME: BLOQUEAR_ATIVIDADE
-- 18. Recuperar e bloquear uma atividade agendada durante a compra de um ingresso.

SELECT ac.id_atividade,
       ac.data,
       ac.horario_inicio,
       ac.horario_fim,
       a.capacidade_maxima

FROM atividade_cronograma ac
INNER JOIN atracao a ON ac.id_atracao = a.id_atracao

WHERE ac.id_atividade = %s
    AND ac.status = 'Agendada'
    AND (ac.data + ac.horario_inicio) > CURRENT_TIMESTAMP

FOR UPDATE OF ac;


-- NOME: CONTAR_INGRESSOS_VENDIDOS
-- 19. Recuperar a quantidade de ingressos pagos associados a uma atividade.

SELECT COUNT(*) AS quantidade
FROM da_acesso da
INNER JOIN ingresso i ON da.id_ingresso = i.id_ingresso
WHERE da.id_atividade = %s
    AND i.status_compra = 'Pago';


-- NOME: INSERIR_INGRESSO
-- 20. Registrar a compra de um ingresso e recuperar seu identificador.

INSERT INTO ingresso (
    preco,
    tipo,
    status,
    data_visita,
    data_compra,
    status_compra,
    cpf_visitante
)
VALUES (
    %s,
    %s,
    'Disponível',
    %s,
    CURRENT_DATE,
    'Pago',
    %s
)
RETURNING id_ingresso;


-- NOME: ASSOCIAR_INGRESSO_ATIVIDADE
-- 21. Associar um ingresso a uma atividade do cronograma.

INSERT INTO da_acesso (
    id_ingresso,
    id_atividade,
    data_hora_entrada
)
VALUES (%s, %s, NULL);

-- NOME: MEUS_INGRESSOS
-- 22. Recuperar os ingressos de um visitante e as atividades
-- às quais cada ingresso dá acesso.

SELECT i.id_ingresso,
       i.tipo,
       i.preco,
       i.status,
       i.status_compra,
       i.data_compra,
       i.data_visita,
       ac.id_atividade,
       ac.id_atracao,
       a.nome_atracao,
       ac.horario_inicio,
       ac.horario_fim,
       da.data_hora_entrada

FROM ingresso i

LEFT JOIN da_acesso da
    ON i.id_ingresso = da.id_ingresso

LEFT JOIN atividade_cronograma ac
    ON da.id_atividade = ac.id_atividade

LEFT JOIN atracao a
    ON ac.id_atracao = a.id_atracao

WHERE i.cpf_visitante = %s

ORDER BY i.data_visita DESC,
         i.id_ingresso DESC,
         ac.horario_inicio;

-- NOME: LISTAR_ATRACOES
-- 23. Recuperar todas as atrações, suas notas médias
-- e suas quantidades de avaliações.

SELECT a.id_atracao,
       a.nome_atracao,
       a.descricao,
       a.tipo,
       ROUND(AVG(v.nota), 2) AS nota_media,
       COUNT(v.nota) AS quantidade_avaliacoes
FROM atracao a
LEFT JOIN avaliacao v ON a.id_atracao = v.id_atracao
GROUP BY a.id_atracao,
         a.nome_atracao,
         a.descricao,
         a.tipo
ORDER BY a.nome_atracao;


-- NOME: CONSULTAR_AVALIACOES
-- 24. Recuperar as avaliações das atrações,
-- com filtro opcional por atração.

SELECT a.id_atracao,
       a.nome_atracao,
       v.nota,
       v.comentario,
       v.data_hora
FROM avaliacao v
INNER JOIN atracao a ON v.id_atracao = a.id_atracao
WHERE (
    %(id_atracao)s::INT IS NULL
    OR a.id_atracao = %(id_atracao)s::INT
)
ORDER BY v.data_hora DESC;


-- NOME: REGISTRAR_AVALIACAO
-- 25. Registrar uma avaliação somente se o visitante
-- tiver participado de uma atividade da atração.

INSERT INTO avaliacao (
    cpf_visitante,
    data_hora,
    comentario,
    nota,
    id_atracao
)
SELECT %(cpf)s,
       CURRENT_TIMESTAMP,
       %(comentario)s,
       %(nota)s,
       %(id_atracao)s
WHERE EXISTS (
    SELECT *
    FROM ingresso i
    INNER JOIN da_acesso da
        ON i.id_ingresso = da.id_ingresso
    INNER JOIN atividade_cronograma ac
        ON da.id_atividade = ac.id_atividade
    WHERE i.cpf_visitante = %(cpf)s
        AND ac.id_atracao = %(id_atracao)s
        AND i.status_compra = 'Pago'
        AND da.data_hora_entrada IS NOT NULL
        AND da.data_hora_entrada <= CURRENT_TIMESTAMP
        AND (ac.data + ac.horario_fim) <= CURRENT_TIMESTAMP
)
RETURNING id_atracao, nota, comentario, data_hora;

-- NOME: ROTINA_ANIMAIS
-- 26. Consultar as informações dos animais e suas últimas
-- alimentações, com identificação da espécie e do recinto.

SELECT a.id_animal,
       e.nome_popular,
       e.nome_cientifico,
       r.nome AS nome_recinto,
       a.status_saude,
       a.data_ultima_alimentacao::TEXT AS data_ultima_alimentacao

FROM animal a
INNER JOIN especie e ON a.id_especie = e.id_especie
INNER JOIN recinto r ON a.id_recinto = r.id_recinto

ORDER BY r.nome, e.nome_popular, a.id_animal;


-- NOME: ROTINA_RECINTOS
-- 27. Consultar as datas das últimas limpezas
-- e manutenções dos recintos.

SELECT id_recinto,
       nome,
       tipo_habitat,
       data_ultima_limpeza::TEXT AS data_ultima_limpeza,
       data_ultima_manutencao::TEXT AS data_ultima_manutencao

FROM recinto

ORDER BY nome;

-- NOME: REGISTRAR_ALIMENTACAO
-- 28. Atualizar a data e o horário da última alimentação de um animal.

UPDATE animal
SET data_ultima_alimentacao = CURRENT_TIMESTAMP
WHERE id_animal = %s
RETURNING id_animal,
          data_ultima_alimentacao::TEXT AS data_ultima_alimentacao;


-- NOME: REGISTRAR_LIMPEZA
-- 29. Atualizar a data da última limpeza de um recinto.

UPDATE recinto
SET data_ultima_limpeza = CURRENT_DATE
WHERE id_recinto = %s
RETURNING id_recinto,
          nome,
          data_ultima_limpeza::TEXT AS data_ultima_limpeza;


-- NOME: REGISTRAR_MANUTENCAO
-- 30. Atualizar a data da última manutenção de um recinto.

UPDATE recinto
SET data_ultima_manutencao = CURRENT_DATE
WHERE id_recinto = %s
RETURNING id_recinto,
          nome,
          data_ultima_manutencao::TEXT AS data_ultima_manutencao;

-- NOME: CAPACIDADE_ATRACOES
-- 31. Consultar a capacidade, os ingressos vendidos,
-- as entradas registradas e as vagas restantes das atividades.

SELECT ac.id_atividade,
       a.id_atracao,
       a.nome_atracao,
       ac.data::TEXT AS data,
       ac.horario_inicio::TEXT AS horario_inicio,
       ac.horario_fim::TEXT AS horario_fim,
       ac.status,
       a.capacidade_maxima,

       COUNT(i.id_ingresso) AS ingressos_vendidos,

       COUNT(i.id_ingresso) FILTER (
           WHERE da.data_hora_entrada <= CURRENT_TIMESTAMP
       ) AS entradas_registradas,

       a.capacidade_maxima - COUNT(i.id_ingresso)
           AS vagas_restantes

FROM atividade_cronograma ac
INNER JOIN atracao a ON ac.id_atracao = a.id_atracao
LEFT JOIN da_acesso da ON ac.id_atividade = da.id_atividade
LEFT JOIN ingresso i ON da.id_ingresso = i.id_ingresso
    AND i.status_compra = 'Pago'

WHERE (%(data_inicio)s::DATE IS NULL
       OR ac.data >= %(data_inicio)s::DATE)

    AND (%(data_fim)s::DATE IS NULL
         OR ac.data <= %(data_fim)s::DATE)

    AND (%(id_atracao)s::INT IS NULL
         OR a.id_atracao = %(id_atracao)s::INT)

GROUP BY ac.id_atividade,
         a.id_atracao,
         a.nome_atracao,
         a.capacidade_maxima

ORDER BY ac.data, ac.horario_inicio, a.nome_atracao;


-- NOME: RELATORIO_FLUXO
-- 32. Consultar o fluxo de visitantes por período,
-- dia da semana e tipo de ingresso.

SELECT da.data_hora_entrada::DATE::TEXT AS data,

       EXTRACT(ISODOW FROM da.data_hora_entrada)::INT
           AS dia_semana,

       i.tipo,

       COUNT(DISTINCT i.cpf_visitante)
           AS quantidade_visitantes,

       COUNT(*) AS quantidade_entradas

FROM ingresso i
INNER JOIN da_acesso da ON i.id_ingresso = da.id_ingresso

WHERE i.status_compra = 'Pago'
    AND da.data_hora_entrada IS NOT NULL
    AND da.data_hora_entrada <= CURRENT_TIMESTAMP

    AND (%(data_inicio)s::DATE IS NULL
         OR da.data_hora_entrada::DATE >= %(data_inicio)s::DATE)

    AND (%(data_fim)s::DATE IS NULL
         OR da.data_hora_entrada::DATE <= %(data_fim)s::DATE)

    AND (%(dia_semana)s::INT IS NULL
         OR EXTRACT(ISODOW FROM da.data_hora_entrada)
            = %(dia_semana)s::INT)

    AND (%(tipo)s::TEXT IS NULL
         OR i.tipo = %(tipo)s::TEXT)

GROUP BY da.data_hora_entrada::DATE,
         dia_semana,
         i.tipo

ORDER BY da.data_hora_entrada::DATE, i.tipo;


-- NOME: RELATORIO_VENDAS
-- 33. Consultar a quantidade de ingressos vendidos
-- e o faturamento por período, tipo e atração.

SELECT i.tipo,
       COUNT(*) AS quantidade_ingressos,
       SUM(i.preco) AS faturamento

FROM ingresso i

WHERE i.status_compra = 'Pago'

    AND (%(data_inicio)s::DATE IS NULL
         OR i.data_compra >= %(data_inicio)s::DATE)

    AND (%(data_fim)s::DATE IS NULL
         OR i.data_compra <= %(data_fim)s::DATE)

    AND (%(tipo)s::TEXT IS NULL
         OR i.tipo = %(tipo)s::TEXT)

    AND (
        %(id_atracao)s::INT IS NULL
        OR EXISTS (
            SELECT *
            FROM da_acesso da
            INNER JOIN atividade_cronograma ac
                ON da.id_atividade = ac.id_atividade
            WHERE da.id_ingresso = i.id_ingresso
                AND ac.id_atracao = %(id_atracao)s::INT
        )
    )

GROUP BY i.tipo

ORDER BY faturamento DESC;

-- NOME: DIETAS_ESPECIES_RECINTOS
-- 34. Recuperar as dietas das espécies e os recintos
-- onde existem animais dessas espécies.

SELECT d.id_dieta,
       e.id_especie,
       e.nome_popular,
       e.nome_cientifico,
       d.descricao,
       d.tipo_alimento,
       d.frequencia,
       d.porcao,
       d.horario::TEXT AS horario,
       r.id_recinto,
       r.nome AS nome_recinto

FROM dieta d

INNER JOIN especie e
    ON d.id_especie = e.id_especie

LEFT JOIN (
    SELECT DISTINCT id_especie, id_recinto
    FROM animal
) ar ON e.id_especie = ar.id_especie

LEFT JOIN recinto r
    ON ar.id_recinto = r.id_recinto

WHERE (%(id_especie)s::INT IS NULL
       OR e.id_especie = %(id_especie)s::INT)

    AND (%(id_recinto)s::INT IS NULL
         OR r.id_recinto = %(id_recinto)s::INT)

ORDER BY e.nome_popular, r.nome, d.horario;


-- NOME: CARGA_FUNCIONARIOS
-- 35. Recuperar os funcionários e a quantidade de recintos
-- e animais sob sua responsabilidade.

WITH responsabilidades AS (

    SELECT cpf_funcionario AS cpf, id_recinto
    FROM alocado

    UNION

    SELECT cpf_biologo AS cpf, id_recinto
    FROM supervisiona

)

SELECT f.cpf,
       p.nome,
       f.cargo,
       f.carga_horaria,
       COUNT(DISTINCT r.id_recinto) AS quantidade_recintos,
       COUNT(DISTINCT a.id_animal) AS quantidade_animais

FROM funcionario f

INNER JOIN pessoa p
    ON f.cpf = p.cpf

LEFT JOIN responsabilidades r
    ON f.cpf = r.cpf

LEFT JOIN animal a
    ON r.id_recinto = a.id_recinto

GROUP BY f.cpf, p.nome, f.cargo, f.carga_horaria

ORDER BY quantidade_recintos DESC,
         quantidade_animais DESC,
         p.nome;

-- NOME: CONSULTAR_ATENDIMENTOS
-- 36. Consultar os atendimentos veterinários com filtros
-- opcionais por animal, tipo e status.

SELECT av.id_atendimento,
       av.id_animal,
       e.nome_popular,
       r.nome AS nome_recinto,
       av.tipo,
       av.data_agendada::TEXT AS data_agendada,
       av.data_realizada::TEXT AS data_realizada,
       av.doenca_diagnosticada,
       av.tratamento,
       av.status,

       ARRAY(
           SELECT p.nome
           FROM realiza_atendimento ra
           INNER JOIN pessoa p ON ra.cpf_veterinario = p.cpf
           WHERE ra.id_atendimento = av.id_atendimento
           ORDER BY p.nome
       ) AS veterinarios,

       ARRAY(
           SELECT ra.cpf_veterinario
           FROM realiza_atendimento ra
           WHERE ra.id_atendimento = av.id_atendimento
       ) AS cpfs_veterinarios

FROM atendimento_veterinario av

INNER JOIN animal a ON av.id_animal = a.id_animal
INNER JOIN especie e ON a.id_especie = e.id_especie
INNER JOIN recinto r ON a.id_recinto = r.id_recinto

WHERE (%(id_animal)s::INT IS NULL
       OR av.id_animal = %(id_animal)s::INT)

    AND (%(tipo)s::TEXT IS NULL
         OR av.tipo = %(tipo)s::TEXT)

    AND (%(status)s::TEXT IS NULL
         OR av.status = %(status)s::TEXT)

ORDER BY av.data_agendada DESC;


-- NOME: AGENDAR_ATENDIMENTO
-- 37. Agendar um atendimento e associá-lo ao veterinário.

WITH novo_atendimento AS (

    INSERT INTO atendimento_veterinario (
        tipo,
        data_agendada,
        data_realizada,
        doenca_diagnosticada,
        tratamento,
        status,
        id_animal
    )

    SELECT %(tipo)s,
           %(data_agendada)s,
           NULL,
           NULL,
           NULL,
           'Agendado',
           a.id_animal

    FROM animal a

    WHERE a.id_animal = %(id_animal)s
        AND %(data_agendada)s::TIMESTAMP > LOCALTIMESTAMP

    RETURNING id_atendimento

)

INSERT INTO realiza_atendimento (
    id_atendimento,
    cpf_veterinario
)

SELECT id_atendimento, %(cpf)s
FROM novo_atendimento

RETURNING id_atendimento, cpf_veterinario;


-- NOME: CONCLUIR_ATENDIMENTO
-- 38. Registrar a realização de um atendimento veterinário,
-- seu diagnóstico e tratamento.

UPDATE atendimento_veterinario av

SET data_realizada = CURRENT_TIMESTAMP,
    doenca_diagnosticada = %(doenca)s,
    tratamento = %(tratamento)s,
    status = 'Realizado'

WHERE av.id_atendimento = %(id_atendimento)s
    AND av.status = 'Agendado'
    AND av.data_agendada <= LOCALTIMESTAMP

    AND EXISTS (
        SELECT *
        FROM realiza_atendimento ra
        WHERE ra.id_atendimento = av.id_atendimento
            AND ra.cpf_veterinario = %(cpf)s
    )

RETURNING id_atendimento,
          tipo,
          status,
          doenca_diagnosticada,
          tratamento,
          data_realizada::TEXT AS data_realizada;


-- NOME: RELATORIO_DOENCAS
-- 39. Recuperar as doenças diagnosticadas, a quantidade
-- de atendimentos, os animais afetados e os tratamentos.

SELECT av.doenca_diagnosticada AS doenca,

       COUNT(*) AS quantidade_diagnosticos,

       COUNT(DISTINCT av.id_animal)
           AS quantidade_animais,

       ARRAY_AGG(DISTINCT av.tratamento) FILTER (
           WHERE av.tratamento IS NOT NULL
       ) AS tratamentos

FROM atendimento_veterinario av

WHERE av.status = 'Realizado'
    AND av.doenca_diagnosticada IS NOT NULL
    AND TRIM(av.doenca_diagnosticada) <> ''

GROUP BY av.doenca_diagnosticada

ORDER BY quantidade_diagnosticos DESC, doenca;

-- NOME: CADASTRAR_DIETA
-- 40. Cadastrar uma dieta para uma espécie existente.

INSERT INTO dieta (
    descricao,
    tipo_alimento,
    frequencia,
    porcao,
    horario,
    id_especie
)

SELECT %(descricao)s,
       %(tipo_alimento)s,
       %(frequencia)s,
       %(porcao)s,
       %(horario)s,
       e.id_especie

FROM especie e
WHERE e.id_especie = %(id_especie)s

RETURNING id_dieta, id_especie;


-- NOME: ALTERAR_DIETA
-- 41. Alterar as informações de uma dieta existente.

UPDATE dieta

SET descricao = %(descricao)s,
    tipo_alimento = %(tipo_alimento)s,
    frequencia = %(frequencia)s,
    porcao = %(porcao)s,
    horario = %(horario)s

WHERE id_dieta = %(id_dieta)s

RETURNING id_dieta,
          id_especie,
          descricao,
          tipo_alimento,
          frequencia,
          porcao,
          horario::TEXT AS horario;


-- NOME: LISTAR_ESPECIES
-- 42. Recuperar as espécies cadastradas.

SELECT id_especie,
       nome_popular,
       nome_cientifico
FROM especie
ORDER BY nome_popular;

-- NOME: CONSULTAR_ALOCACOES
-- 43. Consultar os funcionários alocados e os biólogos
-- responsáveis pela supervisão dos recintos.

SELECT p.cpf,
       p.nome,
       f.cargo,
       r.id_recinto,
       r.nome AS nome_recinto,
       'Alocação' AS responsabilidade

FROM alocado a
INNER JOIN funcionario f ON a.cpf_funcionario = f.cpf
INNER JOIN pessoa p ON f.cpf = p.cpf
INNER JOIN recinto r ON a.id_recinto = r.id_recinto

UNION ALL

SELECT p.cpf,
       p.nome,
       f.cargo,
       r.id_recinto,
       r.nome AS nome_recinto,
       'Supervisão' AS responsabilidade

FROM supervisiona s
INNER JOIN biologo b ON s.cpf_biologo = b.cpf
INNER JOIN funcionario f ON b.cpf = f.cpf
INNER JOIN pessoa p ON f.cpf = p.cpf
INNER JOIN recinto r ON s.id_recinto = r.id_recinto

ORDER BY nome_recinto, nome;


-- NOME: ALOCAR_FUNCIONARIO
-- 44. Alocar um funcionário a um recinto.

INSERT INTO alocado (
    cpf_funcionario,
    id_recinto
)

SELECT f.cpf, r.id_recinto
FROM funcionario f
CROSS JOIN recinto r

WHERE f.cpf = %(cpf)s
    AND r.id_recinto = %(id_recinto)s

ON CONFLICT DO NOTHING

RETURNING cpf_funcionario, id_recinto;


-- NOME: ALOCAR_BIOLOGO
-- 45. Associar um biólogo à supervisão de um recinto.

INSERT INTO supervisiona (
    cpf_biologo,
    id_recinto
)

SELECT b.cpf, r.id_recinto
FROM biologo b
CROSS JOIN recinto r

WHERE b.cpf = %(cpf)s
    AND r.id_recinto = %(id_recinto)s

ON CONFLICT DO NOTHING

RETURNING cpf_biologo, id_recinto;


-- NOME: REMOVER_ALOCACAO
-- 46. Remover a alocação de um funcionário.

DELETE FROM alocado

WHERE cpf_funcionario = %(cpf)s
    AND id_recinto = %(id_recinto)s

RETURNING cpf_funcionario, id_recinto;


-- NOME: REMOVER_SUPERVISAO
-- 47. Remover a supervisão de um biólogo.

DELETE FROM supervisiona

WHERE cpf_biologo = %(cpf)s
    AND id_recinto = %(id_recinto)s

RETURNING cpf_biologo, id_recinto;


-- NOME: CONSULTAR_ACESSOS
-- 48. Consultar os ingressos e seus acessos às atividades.

SELECT i.id_ingresso,
       p.nome AS nome_visitante,
       i.tipo,
       i.status AS status_ingresso,
       i.status_compra,
       ac.id_atividade,
       a.nome_atracao,
       ac.data::TEXT AS data,
       ac.horario_inicio::TEXT AS horario_inicio,
       ac.horario_fim::TEXT AS horario_fim,
       da.data_hora_entrada::TEXT AS data_hora_entrada

FROM da_acesso da

INNER JOIN ingresso i
    ON da.id_ingresso = i.id_ingresso

INNER JOIN pessoa p
    ON i.cpf_visitante = p.cpf

INNER JOIN atividade_cronograma ac
    ON da.id_atividade = ac.id_atividade

INNER JOIN atracao a
    ON ac.id_atracao = a.id_atracao

WHERE (%(id_ingresso)s::INT IS NULL
       OR i.id_ingresso = %(id_ingresso)s::INT)

    AND (%(data)s::DATE IS NULL
         OR ac.data = %(data)s::DATE)

ORDER BY ac.data DESC,
         i.id_ingresso,
         ac.horario_inicio;


-- NOME: BLOQUEAR_INGRESSO
-- 49. Bloquear o ingresso durante o registro de entrada.

SELECT id_ingresso
FROM ingresso

WHERE id_ingresso = %s
    AND status_compra = 'Pago'

FOR UPDATE;


-- NOME: REGISTRAR_ENTRADA
-- 50. Registrar a entrada de um visitante em uma atividade.

UPDATE da_acesso da

SET data_hora_entrada = LOCALTIMESTAMP

FROM ingresso i, atividade_cronograma ac

WHERE da.id_ingresso = i.id_ingresso
    AND da.id_atividade = ac.id_atividade

    AND da.id_ingresso = %(id_ingresso)s
    AND da.id_atividade = %(id_atividade)s

    AND i.status_compra = 'Pago'
    AND da.data_hora_entrada IS NULL

    AND ac.status = 'Agendada'

    AND ac.data = CURRENT_DATE
    AND i.data_visita = ac.data

    AND LOCALTIME BETWEEN ac.horario_inicio
                      AND ac.horario_fim

RETURNING da.id_ingresso,
          da.id_atividade,
          da.data_hora_entrada::TEXT AS data_hora_entrada;


-- NOME: ATUALIZAR_STATUS_INGRESSO
-- 51. Marcar um ingresso como utilizado quando todos
-- os seus acessos tiverem sido registrados.

UPDATE ingresso i

SET status = 'Utilizado'

WHERE i.id_ingresso = %s

    AND EXISTS (
        SELECT *
        FROM da_acesso da
        WHERE da.id_ingresso = i.id_ingresso
    )

    AND NOT EXISTS (
        SELECT *
        FROM da_acesso da
        WHERE da.id_ingresso = i.id_ingresso
            AND da.data_hora_entrada IS NULL
    )

RETURNING status;