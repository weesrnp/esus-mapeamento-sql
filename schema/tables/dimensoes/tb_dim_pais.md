# tb_dim_pais

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de países (códigos CADSUS), referenciada por tb_dim_uf, cadastro individual e avaliação de elegibilidade.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_pais` | `bigint` | sim | PK | Chave primária sequencial da dimensão de país. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `no_pais` | `character varying(500)` | não |  | Nome do país. |  | `inferida` |
| 3 | `co_cadsus` | `character varying(6)` | não |  | Código do país na tabela de domínio do CADSUS. |  | `inferida` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_dim_uf`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
