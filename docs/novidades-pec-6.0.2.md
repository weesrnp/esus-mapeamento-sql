# O que muda no banco com o PEC 6.0.2

A versão 6.0 do e-SUS Prontuário Clínico (publicada em 17/12/2026; instalador Linux build **6.0.2**) acumula todas as evoluções de esquema desde a 5.6.1: migrações de 5.6.2, 5.6.4, 5.6.6, 5.6.8 e 6.0.0 a 6.0.2. Este resumo junta o que quebra em consultas existentes, o que entrou no catálogo e o que mudou nas regras do Data Warehouse.

Para versões anteriores do PEC, o mapa e as consultas continuam nas releases [v2.0.0](https://github.com/weesrnp/esus-mapeamento-sql/releases/tag/v2.0.0) (PEC 5.6.1) e [v1.0.0](https://github.com/weesrnp/esus-mapeamento-sql/releases/tag/v1.0.0) (PEC 5.5.28).

## Antes de atualizar: o que quebra

**`co_fat_cidadao_pec` saiu de `tb_ods_cidadaos_vinculados` (5.6.4).** Como o reprocessamento dos relatórios recria `tb_fat_cidadao_pec` com novos sequenciais, o campo foi removido da ODS de vinculados. Consultas que ligavam a ODS aos fatos por `tb_ods_cidadaos_vinculados.co_fat_cidadao_pec` passam a falhar com coluna inexistente. A orientação oficial do DW é ligar por `co_cidadao` na `tb_fat_cidadao_pec`, ignorando linhas com `st_deletar = 1` e desempatando pelo maior `co_seq_fat_cidadao_pec` (ou montando mapa de chaves por `co_cidadao`, com fallback documental só quando `co_cidadao IS NULL`). Os campos `co_fat_cidadao_pec` das tabelas fato continuam existindo normalmente.

**Cinco campos foram removidos de dois data marts (5.6.8).** Quem lê diretamente os marts precisa trocar pelos substitutos:

| Data mart | Campo removido | Substituto na 5.6.8 / 6.0.2 |
|---|---|---|
| `tb_mrt_desenv_infantil` | `dt_primeira_consulta` | `dt_primeira_conslt_presencial` |
| `tb_mrt_desenv_infantil` | `dt_primeira_visita` | `dt_primeira_visita_acs_tacs` |
| `tb_mrt_desenv_infantil` | `dt_segunda_visita` | `dt_segunda_visita_acs_tacs` |
| `tb_mrt_gestante_puerpera` | `nu_consultas_odonto` | `nu_consultas_odonto_cd_tsb` |
| `tb_mrt_gestante_puerpera` | `nu_visitas_dom_puerperio` | `nu_visitas_puerperio_acs_tacs` |

## O que mudou no Data Warehouse (5.6.2 a 6.0.2)

### ODS de cidadãos vinculados (`tb_ods_cidadaos_vinculados`)
- **Adicionado (5.6.2):** `co_unico_domicilio` (identificador único do domicílio vinculado ao cidadão).
- **Removido (5.6.4):** `co_fat_cidadao_pec`.

### Novos campos nos data marts (5.6.8)
Entraram 19 campos distribuídos em 8 dos 9 marts (`tb_mrt_saude_bucal` não teve troca de colunas):

| Data mart | Novos campos |
|---|---|
| `tb_mrt_condicoes_saude` | `dt_ultimo_procedimento`, `tp_ultimo_procedimento`, `dt_ultima_pratica_cuidado`, `tp_ultima_pratica_cuidado`, `dt_penultima_pratica_cuidado`, `tp_penultima_pratica_cuidado` (CVAT) |
| `tb_mrt_desenv_infantil` | `dt_30_dias_vida`, `dt_6_meses_vida`, `dt_primeira_conslt_presencial`, `dt_primeira_visita_acs_tacs`, `dt_segunda_visita_acs_tacs` |
| `tb_mrt_diabetes` | `dt_ultima_medicao_peso_altura` |
| `tb_mrt_gestante_puerpera` | `nu_visitas_puerperio_acs_tacs`, `nu_consultas_odonto_cd_tsb` |
| `tb_mrt_hipertensao` | `dt_ultima_medicao_peso_altura` |
| `tb_mrt_idoso` | `dt_ultima_consulta` |
| `tb_mrt_saude_mulher` | `dt_ult_solic_hpv_colo_ut`, `dt_ult_aval_hpv_colo_ut` (teste molecular de HPV, SIGTAP `0202100251`) |
| `tb_mrt_vacina` | `nu_idade_gestacional_semanas` (idade gestacional na aplicação da dTpa) |

### Alterações de regras de cálculo no DW (5.6.8)
- **Peso e altura por dia:** medições de peso e altura passam a contar **dias** em que houve registro de peso e de altura, no mesmo atendimento ou em registros diferentes no mesmo dia. Sete registros no mesmo dia contam como um único dia. As consultas de C3, C4 e C5 deste repositório foram atualizadas para seguir essa regra.
- **Visitas domiciliares:** nos marts de hipertensão, diabetes, idoso, desenvolvimento infantil e pré-natal, passam a contar apenas visitas de ACS ou TACS; nos marts crônicos/idoso, a penúltima visita passa a ser a mais recente feita 30 ou mais dias antes da última.
- **Puerpério:** `nu_consultas_puerperio` e `dt_ult_consulta_puerperio` passam a considerar também os CID-10 `Z37` e `Z38` (incorporados na consulta de C3 por equipe deste repositório).

## Novas tabelas em produção (26 objetos)

Tabelas que na 5.6.1 ainda estavam atrás de contextos experimentais (`next`) foram promovidas ao esquema padrão da 6.0.2. Nenhuma tabela foi removida entre a 5.6.1 e a 6.0.2; o total passa de **1.188** para **1.214** tabelas (além das **7** visões materializadas), **11.057** colunas e **1.721** chaves estrangeiras.

| Módulo | Tabelas criadas |
|---|---|
| **e-SUS Regulação (11)** | `tb_solicitacao_esus_reg`, `tb_solic_item_esus_reg`, `tb_solic_evol_status_esus_reg`, `tb_solic_evol_risco_esus_reg`, `tb_classif_risco_esus_reg`, `tb_procedimento_esus_reg`, `tb_status_esus_reg` e 4 trilhas de auditoria (`ta_solic*`) |
| **e-SUS SINAN (9)** | `tb_notificacao_sinan`, `rl_notificacao_sinan_agravo`, `tb_notificacao_sinan_envio`, `tb_cnae_sinan`, `tb_pais_sinan`, `tb_regiao_administrativa_sinan` e 3 trilhas (`ta_notificacao_sinan*`) |
| **Mapa do Território (4)** | `tb_poligono_territorio`, `tb_categoria_camada_territorio`, `tb_geojson_collection`, `tb_geojson_feature` |
| **Receituário SNCR (2)** | `tb_numeracao_receita_sncr` e `ta_numeracao_receita_sncr` |

Colunas adicionadas em tabelas transacionais existentes: `tp_receita_adendo` em `tb_medicamento_catmat` (e `ta_medicamento_catmat`) e `co_numeracao_receita_sncr` em `tb_receita_medicamento` (e `ta_receita_medicamento`).

## Novidades de uso da versão 6.0

Resumo das notas oficiais publicadas em 17/12/2026 (`Versoes/versao_6_0`):

- **Integração com o e-SUS Regulação:** solicitação de consultas especializadas, exames e procedimentos direto do Plano do atendimento (individual e odontológico), com envio automático na finalização (exige certificado digital municipal e Identificador solicitante).
- **Integração com o e-SUS SINAN:** notificação compulsória direto no atendimento (somente fluxo de notificação; investigação segue no e-SUS SINAN; exige certificado municipal e Login GOV.BR ouro). Contempla inicialmente 10 CID-10: `A93.0` (Febre de Oropouche), `B04` (Mpox), `B33.3` (HTLV), `B42` (Esporotricose humana), `D57` (Doença falciforme), `R49` (Distúrbios de voz relacionados ao trabalho), `Z20.5`, `Z20.8`, `Z22.6` e `Z22.8`.
- **Mapa do Território:** visualização geográfica dos imóveis adscritos com geolocalização (latitude/longitude vindas do e-SUS Território), filtros cadastrais, criação de camadas/áreas, consulta ao prontuário familiar e exportação de lista de visitas em CSV.
- **Errata e nota complementar:** registro de complemento ou correção no histórico de atendimentos já finalizados, restrito à lotação original, com filtro dedicado no histórico.
- **Listas temáticas ampliadas:** passam a considerar todas as origens de dados (SOAP, CDS, apps e-SUS APS, importações LEDI e migrações), com filtro padrão de atendimento individual nos últimos 3 anos (removível) e processamento diário noturno.
- **Pré-natal e puerpério para mais perfis:** liberação de visualização para ACS, ASB e TACS (TACS com acesso adicional às medições da gestante e do puerpério).
- **Teleconsulta:** validação obrigatória do campo "Forma de participação" na finalização quando há procedimento administrativo SIGTAP de teleconsulta.
- **Filtros de boas práticas:** novos filtros no Acompanhamento de Condições de Saúde e no Acompanhamento de Pessoas Vinculadas (CVAT).
- **Correções da 6.0:** ajuste na ordem dos imunobiológicos no calendário vacinal, remoção automática do SIGTAP `03.01.01.038-2` (estratificação de risco cardiovascular) quando os critérios originadores são apagados e correção do botão Voltar no Mapa do Território.

## Como foi conferido

1. O esquema completo (`schema/schema.json` e `schema/tables/`) foi extraído em modo somente leitura de um PostgreSQL 9.6 atualizado com o instalador oficial da **6.0.2** (`e-SUS-APS-PEC-6.0.2-Linux64.jar`, Java 17).
2. Os **41 arquivos** de `sql/` passaram pelo `scripts/validate_sql.py` no PostgreSQL 9.6 da 6.0.2 com 0 falhas: **39 consultas `SELECT`** e os `SELECT`s das **2 views** de staging (`modelagem_dw/04`) via `EXPLAIN`, mais a **1 função PL/pgSQL** (`cadastro_e_territorio/04`) classificada como DDL.
3. Na suíte versionada [`tests/pglite/`](../tests/pglite), as 39 consultas analíticas e os 2 scripts DDL foram executados em PostgreSQL sintético (PGlite 0.6.3) sobre o esquema 6.0.2, junto de **17 cenários de regressão** cobrindo vínculo ambíguo no mesmo recorte e entre equipes (C3, C4, C5 e C7), vacinação consolidada entre múltiplos registros DW (`imunizacao/02` e `03`), duplicidade de CPF no C5 nominal (`CONFLITO` + `INDETERMINADO`) e agregação diária de peso/altura (C3, C4 e C5).
4. `scripts/audit_publicacao.py` e a suíte `tests/test_e2e.py` rodaram com 0 achados e 0 falhas.

Nota sobre LEDI: a documentação oficial publicada em `integracao.esusaps.bridge.ufsc.tech` permanece na versão LEDI `8.7.5` (compatível com PEC 5.6.2 ou superior); este mapa acompanha o esquema real da instalação 6.0.2, sem prometer equivalência oficial à apuração do SIAPS.
