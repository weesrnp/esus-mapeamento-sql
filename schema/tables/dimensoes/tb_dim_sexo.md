# tb_dim_sexo

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena o domínio de sexo do cidadão (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_sexo` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do sexo. |  | `oficial` |
| 3 | `ds_sexo` | `character varying(100)` | não |  | Descrição do sexo. |  | `oficial` |
| 4 | `sg_sexo` | `character varying(100)` | não |  | Sigla do sexo. |  | `oficial` |
| 5 | `co_ordem` | `integer` | não |  | Código para ordenação do sexo. |  | `oficial` |

Referenciada por: `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atvdd_coletiva_part`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`, `tb_fat_cidadao_pec`, `tb_fat_cuidado_compartilhado`, `tb_fat_marca_consumo_alimnt`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_vacinacao`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
