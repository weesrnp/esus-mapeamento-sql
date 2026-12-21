-- titulo: Cobertura Vacinal do Esquema Básico (1 Ano) por Equipe
-- categoria: imunizacao
-- tabelas: tb_dim_dose_imunobiologico, tb_dim_equipe, tb_dim_imunobiologico, tb_dim_unidade_saude, tb_fat_cidadao_pec, tb_fat_vacinacao, tb_fat_vacinacao_vacina
-- parametros: -
-- uso: somente leitura (SET default_transaction_read_only = on)
-- limitacoes: conta dose em qualquer idade (o C2 exige dose na idade certa); não verifica intervalos mínimos entre doses nem reforços; janela relativa a CURRENT_DATE

-- Cobertura Vacinal de Esquema Básico (< 1 ano) por Equipe e Unidade
-- Deduplica a criança por co_cidadao e agrega doses de todos os registros DW ligados à mesma pessoa.
-- Tempo de execução estimado: < 1.5s
WITH coorte_criancas AS (
    SELECT DISTINCT ON (coalesce('c' || c.co_cidadao::text, 'r' || c.co_seq_fat_cidadao_pec::text))
        coalesce('c' || c.co_cidadao::text, 'r' || c.co_seq_fat_cidadao_pec::text) AS pessoa_key,
        c.co_cidadao,
        c.co_seq_fat_cidadao_pec,
        c.no_cidadao,
        c.co_dim_tempo_nascimento,
        c.co_dim_unidade_saude_vinc,
        c.co_dim_equipe_vinc
    FROM tb_fat_cidadao_pec c
    WHERE COALESCE(c.st_faleceu, 0) = 0
      AND COALESCE(c.st_deletar, 0) <> 1
      AND c.co_dim_tempo_nascimento IS NOT NULL
      AND c.co_dim_tempo_nascimento <> 30001231
      AND c.co_dim_tempo_nascimento BETWEEN TO_CHAR(CURRENT_DATE - INTERVAL '24 months', 'YYYYMMDD')::bigint AND TO_CHAR(CURRENT_DATE - INTERVAL '12 months', 'YYYYMMDD')::bigint
    ORDER BY coalesce('c' || c.co_cidadao::text, 'r' || c.co_seq_fat_cidadao_pec::text), c.co_seq_fat_cidadao_pec DESC
),
ids_crianca AS (
    SELECT f.co_seq_fat_cidadao_pec AS id, cc.pessoa_key
    FROM tb_fat_cidadao_pec f
    JOIN coorte_criancas cc ON f.co_cidadao = cc.co_cidadao
    UNION
    SELECT cc.co_seq_fat_cidadao_pec, cc.pessoa_key
    FROM coorte_criancas cc
    WHERE cc.co_cidadao IS NULL
),
vacinas_crianca AS (
    SELECT
        ic.pessoa_key,
        -- Verificação Pentavalente 3 Doses (Código SIPNI 42)
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '42'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2', 'D3')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_penta,
        -- Verificação VIP 3 Doses (Código SIPNI 22)
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '22'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2', 'D3')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_vip,
        -- Verificação Pneumo 10 2 Doses (Código SIPNI 26)
        COUNT(DISTINCT CASE
            WHEN dim_imuno.nu_identificador = '26'
             AND UPPER(dim_dose.sg_dose_imunobiologico) IN ('D1', 'D2')
            THEN UPPER(dim_dose.sg_dose_imunobiologico)
        END) AS doses_pneumo
    FROM tb_fat_vacinacao fv
    INNER JOIN ids_crianca ic ON ic.id = fv.co_fat_cidadao_pec
    INNER JOIN tb_fat_vacinacao_vacina fvv ON fvv.co_fat_vacinacao = fv.co_seq_fat_vacinacao
    INNER JOIN tb_dim_imunobiologico dim_imuno ON dim_imuno.co_seq_dim_imunobiologico = fvv.co_dim_imunobiologico
    INNER JOIN tb_dim_dose_imunobiologico dim_dose ON dim_dose.co_seq_dim_dose_imunobiologico = fvv.co_dim_dose_imunobiologico
    GROUP BY ic.pessoa_key
)
SELECT
    COALESCE(eq.no_equipe, 'SEM EQUIPE VINCULADA') AS equipe,
    COALESCE(un.no_unidade_saude, 'SEM UBS') AS unidade_saude,
    COUNT(cc.pessoa_key) AS total_criancas_coorte,
    SUM(CASE WHEN vc.doses_penta >= 3 AND vc.doses_vip >= 3 AND vc.doses_pneumo >= 2 THEN 1 ELSE 0 END) AS criancas_esquema_completo,
    ROUND(
        (SUM(CASE WHEN vc.doses_penta >= 3 AND vc.doses_vip >= 3 AND vc.doses_pneumo >= 2 THEN 1 ELSE 0 END)::numeric /
        NULLIF(COUNT(cc.pessoa_key), 0)) * 100, 2
    ) AS pct_cobertura_esquema_basico
FROM coorte_criancas cc
LEFT JOIN vacinas_crianca vc ON vc.pessoa_key = cc.pessoa_key
LEFT JOIN tb_dim_equipe eq ON eq.co_seq_dim_equipe = cc.co_dim_equipe_vinc
LEFT JOIN tb_dim_unidade_saude un ON un.co_seq_dim_unidade_saude = cc.co_dim_unidade_saude_vinc
GROUP BY eq.no_equipe, un.no_unidade_saude
ORDER BY pct_cobertura_esquema_basico ASC;
