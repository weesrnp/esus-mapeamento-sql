# Histórico de alterações

## 2026-12-20 — correções de ambiguidade e vacinação (v3.0.1)

Correções pontuais após validação independente da tag `v3.0.0` (15 cenários sintéticos + PostgreSQL 9.6.24).

### Consultas
- **Unicidade global no fallback documental (`mapa`):** em todas as 15 consultas com CTE `mapa` (C7 `busca_ativa/02`, M-CHAT `busca_ativa/09`, Bolsa Família `busca_ativa/10` a `13`, `cadastro_e_territorio/01` e `07`, C3 `01`, `10`, `11`, C4 `05`, vínculo `09`, C5 `13` e painel `14`), a verificação de CPF/CNS duplicado agora ocorre sobre a base inteira (`tb_ods_cidadaos_vinculados` ou `tb_cidadao` no PBF) **antes** do recorte por INE, idade ou sexo. Fato órfão (`co_cidadao IS NULL`) com documento duplicado entre equipes nunca é atribuído.
- **C5 nominal (`indicadores_cofinanciamento/12`):** em conflito de CPF (mais de um `co_cidadao` na ODS), as práticas `(A)` a `(D)` e contagens retornam `INDETERMINADO (conflito de CPF)` sem misturar evidências de pessoas diferentes; no caso único, o fallback de CNS também valida unicidade global na ODS.
- **C3 nominal (`indicadores_cofinanciamento/10`):** alinhado à versão por equipe (`11`): peso e altura agregados por dia, PA por dias distintos e CID-10 `Z37`/`Z38` no puerpério.
- **Vacinação (`imunizacao/02` e `03`):** deduplicação por `co_cidadao` (registro ativo com maior `co_seq_fat_cidadao_pec`) e consolidação das doses de todos os registros DW ligados ao mesmo `co_cidadao`; `imunizacao/02` passa a verificar doses por `sg_dose_imunobiologico` (`D1`/`D2`/`D3`, e `D1`/`D2` para Pneumo 10) em vez do id da dimensão. Cabeçalho de `imunizacao/03` atualizado deixando explícito que é consulta parcial (sem intervalos mínimos, 2ª dose de tríplice viral ou reforço de VIP aos 15 meses).

### Testes e documentação
- Bateria sintética PGlite versionada em [`tests/pglite/`](../tests/pglite) (`prepare.py`, `check.mjs`, `fixtures.mjs` com 17 cenários de regressão).
- Contagem de validação detalhada com precisão: **39 consultas SELECT + 2 views de staging (`EXPLAIN` nos SELECTs) + 1 função PL/pgSQL (DDL) = 41 arquivos**.

## 2026-12-20 — PEC 6.0.2 (v3.0.0)

O mapa e as consultas passam a acompanhar o PEC **6.0.2** (versão 6.0 do e-SUS Prontuário Clínico). As versões anteriores seguem disponíveis nas releases v2.0.0 (PEC 5.6.1) e v1.0.0 (PEC 5.5.28). Detalhes em [novidades-pec-6.0.2.md](novidades-pec-6.0.2.md).

### Esquema
- Extraído em modo somente leitura de uma instalação PostgreSQL 9.6 atualizada com o instalador oficial da 6.0.2: **1.214 tabelas** e **7 visões materializadas** (1.221 objetos), **11.057 colunas** e **1.721 chaves estrangeiras**.
- Entraram **26 tabelas** promovidas ao esquema padrão: e-SUS Regulação (11), e-SUS SINAN (9), Mapa do Território (4) e numeração de receita SNCR (2). Nenhuma tabela foi removida.
- `tb_ods_cidadaos_vinculados` ganhou `co_unico_domicilio` (5.6.2) e perdeu `co_fat_cidadao_pec` (5.6.4).
- Oito data marts (`tb_mrt_*`) incorporaram os 19 campos novos e a remoção dos 5 campos descontinuados da 5.6.8; `tb_medicamento_catmat` ganhou `tp_receita_adendo` e `tb_receita_medicamento` ganhou `co_numeracao_receita_sncr`.

### Consultas (correções de regra e integridade)
- **C7 busca ativa nominal (`busca_ativa/02`) e CTE `mapa` em C3/C4/C5:** identidade resolvida de forma inequívoca — quando `tb_fat_cidadao_pec.co_cidadao` está preenchido, ele prevalece e o registro não é associado a outra pessoa por CPF/CNS conflitante; o fallback documental vale só quando `co_cidadao IS NULL` e sem ambiguidade.
- **Vacinação nominal (`imunizacao/03`):** deixou de usar `MAX(co_seq_dim_dose_imunobiologico) < 3` e passou a conferir a presença distinta de `D1`, `D2` e `D3` (via `sg_dose_imunobiologico`) para pentavalente e VIP, e ao menos uma dose válida (`D1`, `D2`, `DU`, `D`) para tríplice viral.
- **C5 nominal (`indicadores_cofinanciamento/12`):** `ORDER BY` determinístico na ODS, agregação sem subconsulta escalar (não aborta mais com erro `21000` nem oculta duplicidade quando um CPF aparece em dois `co_cidadao`) e prática C verificada por dia.
- **C3, C4 e C5 por equipe (`indicadores_cofinanciamento/11`, `05`, `13`):** peso e altura agregados por pessoa e dia (`HAVING bool_or(...) AND bool_or(...)`, alinhado à regra 5.6.8+), contando dias distintos em vez de registros no C3 (PA e antropometria) e incluindo CID-10 `Z37` e `Z38` no puerpério do C3.
- **Cabeçalhos:** corrigida a lista de tabelas de `busca_ativa/08` (`tb_fat_atd_ind_procedimentos` no lugar de `tb_fat_proced_atend`) e o campo `-- uso:` de `cadastro_e_territorio/04` (DDL em banco de apoio, não somente leitura).

### Validação e documentação
- Validado em duas camadas distintas: `EXPLAIN` (planejamento) no PostgreSQL 9.6 real da 6.0.2 (0 falhas) e execução sintética em PGlite com 8 cenários de regressão sobre o esquema 6.0.2.
- Novo `novidades-pec-6.0.2.md`, duas armadilhas novas (20 e 21), README atualizado diferenciando os 39 SQLs analíticos dos 2 scripts DDL e descrevendo o C7 como busca ativa nominal da prática A.

## 2026-11-10 — PEC 5.6.1 (v2.0.0)

O mapa e as consultas passam a acompanhar o PEC 5.6.1. A versão para a 5.5.28 fica na release v1.0.0. Detalhes das mudanças do banco em [novidades-pec-5.6.1.md](novidades-pec-5.6.1.md).

### Esquema
- Extraído de um PostgreSQL 9.6 vazio, criado com o migrador oficial da 5.6.1: 1.188 tabelas e 7 visões materializadas, 10.796 colunas e 1.688 chaves estrangeiras.
- Entraram 19 objetos: a fato `tb_fat_problema_condicao`, os 9 data marts `tb_mrt_*`, a visão `mv_busca_ativa_vacina_gest_mrt` e tabelas de errata, documentos do cidadão, agendamento de visita a imóvel e fila de vínculos.
- Saíram 8 tabelas de relatórios operacionais (`tb_fat_rel_op_*`, `tb_fat_consolidado_cidadao_fai/fci/fvd` e afins) e 6 colunas (5 sem uso e `st_reprocessar_vinculo`, trocada pela fila de vínculos).
- `tb_acomp_cidadaos_vinculados` virou `tb_ods_cidadaos_vinculados`, e `tb_acomp_cidadaos_vinc_prcs` virou `tb_etl_cidadaos_vinc_prcs`.
- Novo grupo `data_marts` no mapa, e a tabela de vinculados passou para `cadastro_e_territorio`.
- As tabelas experimentais do instalador (e-SUS Regulação, SINAN, território em GeoJSON e CID-11) ficaram de fora: elas só são criadas com contextos que a instalação padrão não ativa.

### Consultas
- 17 consultas trocaram `tb_acomp_cidadaos_vinculados` por `tb_ods_cidadaos_vinculados`.
- As 41 passam no `EXPLAIN` no banco da 5.6.1 (40 consultas e a função `fn_validar_cns`, que é DDL).
- Conferido também numa instalação de produção atualizada para a 5.6.1: catálogo idêntico ao mapa (1.195 objetos, 10.796 colunas, 1.688 chaves estrangeiras) e as 41 consultas passam no `EXPLAIN`.

### Documentação
- Novo `novidades-pec-5.6.1.md` e duas armadilhas novas: a tabela de vinculados renomeada e o cidadão nulo em `tb_fat_problema_condicao`.
- Capa, imagem de prévia, README e índices atualizados para a 5.6.1.

## 2026-10-20 — consultas revisadas

19 das 30 consultas retiradas voltaram ao catálogo, que passa a ter 41. As outras 11 eram duplicadas ou estavam fora do escopo e foram apagadas.

- Regras conferidas com as notas metodológicas do Ministério da Saúde: C1 (demanda programada sobre o total, parâmetro em sino), C3 prática A, C4 (6 boas práticas), C7 prática A, B3 (Ótimo de 3% a menos de 10%), M1 (média de atendimentos por pessoa atendida pela eMulti) e dimensão Cadastro do vínculo.
- Pessoa casada por `co_cidadao`, CPF ou CNS em todas as listas e indicadores, como no C3 e no C5.
- Bolsa Família: o arquivo importado é casado com o cidadão por NIS, CPF ou CNS, conforme o tipo do documento.
- Janelas por parâmetro (`:ini`, `:fim`); nenhuma data fixa nem `CURRENT_DATE`.
- Saídas sem endereço, telefone, nome da mãe ou NIS; CPF e CNS mascarados.
- Tipo de demanda, desfecho de visita e tipo de saída do cadastro lidos pela descrição da dimensão, porque o código muda entre versões.
- As 19 passam no `EXPLAIN` no PostgreSQL 16 e no 9.6, ambos só com o esquema do PEC 5.5.28.
- `validate_sql.py` ganhou amostras para `:'nu_ine'` e `:pessoas_parametro`.

## 2026-10-20 — primeira versão pública

Validado contra o schema oficial do PEC 5.5.28 (PostgreSQL 16, banco sem dados) e contra uma instalação em produção (PostgreSQL 9.6), só com `EXPLAIN`.

### Esquema
- Mapa regenerado do PEC 5.5.28: 1.180 tabelas e 6 visões materializadas (antes, 642 tabelas). Entraram as `tl_` (histórico Envers), `ta_` (auditoria) e `rl_` (relacionamentos).
- Saíram 8 visões que existiam só numa instalação (`stg_*`, `vw_*`). O extrator agora usa só os prefixos oficiais e limpa a pasta gerada antes de regravar.

### Consultas
- O catálogo ficou com 22 consultas. Todas passam no `EXPLAIN` no PostgreSQL 9.6 e 16; a função `fn_validar_cns` foi testada com CNS definitivos e provisórios.
- 30 consultas saíram para revisão: 12 não rodavam (coluna inexistente) e as demais tinham regra de indicador errada, dado pessoal sem máscara ou eram duplicadas.
- CPF e CNS mascarados nas buscas ativas; endereço, telefone e nome da mãe retirados da saída.
- Parâmetros de INE entre aspas (`:'ine_1'`).
- Cada consulta com problema conhecido traz a linha `-- limitacoes:` no cabeçalho.

### Scripts
- `validate_sql.py` lê a conexão só do ambiente, aceita senha com caracteres especiais, valida também as consultas marcadas para revisão e embute as visões definidas no repositório.
- `build_graph.py` não depende mais de objetos de apoio fixos.

### Testes
- Rodam num clone limpo: os que precisam de banco, Node.js ou do arquivo de termos privados são pulados quando o recurso não existe.
- Novos testes: esquema só com objetos oficiais, embutimento de visões no `EXPLAIN` e validador sem leitura de arquivo de configuração.

### Documentação
- `armadilhas.md`: corrigido o item sobre óbito e mudança no cadastro individual; novos itens sobre pessoa com vários registros no DW, CID sem ponto, tabelas de histórico, aspas em parâmetros e PostgreSQL 9.6.
