# tb_dim_cid

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão da Classificação Internacional de Doenças (CID-10), usada para problemas/condições, encaminhamentos e atenção domiciliar.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_cid` | `bigint` | sim | PK | Chave primária sequencial da dimensão de CID-10. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_cid` | `character varying(10)` | não |  | Código CID-10 gravado sem ponto (ex.: 'E110', não 'E11.0'). |  | `campo` |
| 3 | `no_cid` | `character varying(500)` | não |  | Descrição da doença ou condição na CID-10. |  | `inferida` |
| 4 | `st_ativo` | `integer` | não |  | Indicador de código CID-10 ativo para uso. | 0 = inativo; 1 = ativo | `inferida` |
| 5 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |
| 6 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_odonto_problemas`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cuidado_compartilhado`, `tb_fat_problema_condicao`, `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
