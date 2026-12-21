-- titulo: Busca Ativa Nominal de Crianças com Vacinação Atrasada
-- categoria: imunizacao
-- tabelas: tb_cidadao, tb_dim_dose_imunobiologico, tb_dim_equipe, tb_dim_imunobiologico, tb_fat_cidadao_pec, tb_fat_vacinacao, tb_fat_vacinacao_vacina
-- parametros: -
-- uso: somente leitura (SET default_transaction_read_only = on)
-- limitacoes: consulta parcial — confere D1, D2 e D3 distintas para penta e VIP e ao menos 1 dose válida de tríplice viral, sem conferir intervalos mínimos, 2ª dose da tríplice viral ou reforço de VIP aos 15 meses; agrega só registros DW que compartilham co_cidadao

-- Busca Ativa Nominal de Crianças Faltosas (< 2 anos) para Ação Territorial ACS
-- Deduplica por co_cidadao e consolida doses de todos os registros DW ligados inequivocamente à mesma criança.
-- CPF mascarado; endereço, telefone e nome da mãe ficam de fora (a equipe consulta no prontuário).
WITH criancas_alvo AS (
    SELECT DISTINCT ON (c.co_cidadao)
        c.co_cidadao,
        c.co_seq_fat_cidadao_pec,
        c.no_cidadao,
        CONCAT(SUBSTRING(cid.nu_cpf, 1, 3), '.***.***-', SUBSTRING(cid.nu_cpf, 10, 2)) AS nu_cpf_mascarado,
        cid.dt_nascimento,
        cid.nu_micro_area,
        c.co_dim_equipe_vinc
    FROM tb_fat_cidadao_pec c
    JOIN tb_cidadao cid ON c.co_cidadao = cid.co_seq_cidadao
    WHERE COALESCE(c.st_faleceu, 0) = 0
      AND COALESCE(c.st_deletar, 0) <> 1
      AND cid.dt_nascimento BETWEEN (CURRENT_DATE - INTERVAL '24 months') AND (CURRENT_DATE - INTERVAL '6 months')
    ORDER BY c.co_cidadao, c.co_seq_fat_cidadao_pec DESC
),
ids_crianca AS (
    SELECT f.co_seq_fat_cidadao_pec AS id, ca.co_cidadao
    FROM tb_fat_cidadao_pec f
    JOIN criancas_alvo ca ON f.co_cidadao = ca.co_cidadao
),
historico_vacinal AS (
    SELECT
        ic.co_cidadao,
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '42'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2', 'D3')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_penta,
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '22'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2', 'D3')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_vip,
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '24'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2', 'DU', 'D')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_scr
    FROM tb_fat_vacinacao fv
    INNER JOIN ids_crianca ic ON ic.id = fv.co_fat_cidadao_pec
    INNER JOIN tb_fat_vacinacao_vacina fvv ON fvv.co_fat_vacinacao = fv.co_seq_fat_vacinacao
    INNER JOIN tb_dim_imunobiologico dim_imuno ON dim_imuno.co_seq_dim_imunobiologico = fvv.co_dim_imunobiologico
    INNER JOIN tb_dim_dose_imunobiologico dim_dose ON dim_dose.co_seq_dim_dose_imunobiologico = fvv.co_dim_dose_imunobiologico
    GROUP BY ic.co_cidadao
)
SELECT
    eq.no_equipe,
    ca.nu_micro_area AS microarea_acs,
    ca.no_cidadao AS nome_crianca,
    ca.nu_cpf_mascarado AS cpf,
    ca.dt_nascimento,
    AGE(CURRENT_DATE, ca.dt_nascimento) AS idade_atual,
    CASE
        WHEN COALESCE(hv.doses_penta, 0) < 3 THEN 'PENTAVALENTE ATRASADA;'
        ELSE ''
    END ||
    CASE
        WHEN COALESCE(hv.doses_vip, 0) < 3 THEN ' VIP POLIO ATRASADA;'
        ELSE ''
    END ||
    CASE
        WHEN AGE(CURRENT_DATE, ca.dt_nascimento) >= INTERVAL '12 months' AND COALESCE(hv.doses_scr, 0) < 1 THEN ' TRÍPLICE VIRAL ATRASADA;'
        ELSE ''
    END AS pendencias_vacinais
FROM criancas_alvo ca
LEFT JOIN historico_vacinal hv ON hv.co_cidadao = ca.co_cidadao
LEFT JOIN tb_dim_equipe eq ON eq.co_seq_dim_equipe = ca.co_dim_equipe_vinc
WHERE COALESCE(hv.doses_penta, 0) < 3
   OR COALESCE(hv.doses_vip, 0) < 3
   OR (AGE(CURRENT_DATE, ca.dt_nascimento) >= INTERVAL '12 months' AND COALESCE(hv.doses_scr, 0) < 1)
ORDER BY eq.no_equipe, ca.nu_micro_area, ca.dt_nascimento DESC;
