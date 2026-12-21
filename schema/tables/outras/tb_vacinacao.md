# tb_vacinacao

Tipo: tabela  
Grupo: outras  
Colunas: 6

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_vacinacao` | `bigint` | sim | PK |
| 2 | `st_viajante` | `integer` | não |  |
| 3 | `st_comunicante_hanseniase` | `integer` | não |  |
| 4 | `co_atend_prof` | `bigint` | não | FK → tb_atend_prof |
| 5 | `co_prontuario` | `bigint` | não | FK → tb_prontuario |
| 6 | `no_condicao_maternal` | `character varying(20)` | não |  |

Referenciada por: `tb_registro_vacinacao`
