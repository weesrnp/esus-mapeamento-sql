# tb_antecedente

Tipo: tabela  
Grupo: outras  
Colunas: 31

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_prontuario` | `bigint` | sim | PK |
| 2 | `ds_observacao` | `character varying(4000)` | não |  |
| 3 | `ds_aborto` | `character varying(255)` | não |  |
| 4 | `ds_parto` | `character varying(255)` | não |  |
| 5 | `qt_aborto` | `character varying(255)` | não |  |
| 6 | `ds_natimorto` | `character varying(255)` | não |  |
| 7 | `ds_recem_nascido` | `character varying(255)` | não |  |
| 8 | `ds_cesaria` | `character varying(255)` | não |  |
| 9 | `ds_parto_domiciliar` | `character varying(255)` | não |  |
| 10 | `ds_filho_vivo` | `character varying(255)` | não |  |
| 11 | `ds_obito_antes_primeira_semana` | `character varying(255)` | não |  |
| 12 | `ds_gestacao` | `character varying(255)` | não |  |
| 13 | `ds_parto_vaginal` | `character varying(255)` | não |  |
| 14 | `ds_obito_apos_primeira_semana` | `character varying(255)` | não |  |
| 15 | `dt_ultimo_parto` | `timestamp without time zone` | não |  |
| 16 | `qt_recem_nascido_acima` | `character varying(255)` | não |  |
| 17 | `qt_nascidos_vivos` | `character varying(255)` | não |  |
| 18 | `dt_ultima_atualizacao_pessoal` | `timestamp with time zone` | não |  |
| 19 | `dt_ultima_atualizacao_gestacnl` | `timestamp with time zone` | não |  |
| 20 | `nu_peso` | `character varying(255)` | não |  |
| 21 | `nu_altura` | `character varying(255)` | não |  |
| 22 | `nu_perimetro_cefalico` | `character varying(255)` | não |  |
| 23 | `nu_apgar_um` | `character varying(255)` | não |  |
| 24 | `nu_apgar_cinco` | `character varying(255)` | não |  |
| 25 | `nu_apgar_dez` | `character varying(255)` | não |  |
| 26 | `tp_gravidez` | `character varying(255)` | não |  |
| 27 | `tp_parto` | `character varying(255)` | não |  |
| 28 | `nu_ig_semanas` | `character varying(255)` | não |  |
| 29 | `nu_ig_dias` | `character varying(255)` | não |  |
| 30 | `dt_ultima_atualizacao_puericu` | `timestamp with time zone` | não |  |
| 31 | `co_desfecho_ultima_gestacao` | `character varying(255)` | não |  |

Referenciada por: `tb_antecedente_familiar_ciap`
