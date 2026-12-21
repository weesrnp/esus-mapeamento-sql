import { PGlite } from '@electric-sql/pglite';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const work = path.join(here, 'work');
const sql = JSON.parse(fs.readFileSync(path.join(work, 'queries.json'), 'utf8'));
const pick = (dir, n) => sql.find(([p]) => p.startsWith(`sql/${dir}/${n}_`))[1];

const cpf = (n) => String(n).padStart(11, '0');
const ine = (n) => String(n).padStart(10, '0');
const CPF_A = cpf(1);
const CPF_B = cpf(2);
const CPF_C = cpf(3);
const CPF_DUP = '12345678901';
const INE_0 = ine(0);
const INE_1 = ine(1);

const db = new PGlite();
await db.exec(fs.readFileSync(path.join(work, 'schema.sql'), 'utf8'));

const evalq = async (q) => (await db.query(q)).rows;
const counts = async (q, col) => Number((await evalq(q))[0][col]);
const pass = (msg) => console.log('OK ' + msg);

await db.exec(`
INSERT INTO tb_cidadao(co_seq_cidadao, st_faleceu) VALUES (1, 0), (2, 0);
INSERT INTO tb_ods_cidadaos_vinculados(co_cidadao, no_cidadao, nu_ine_vinc_equipe, dt_nascimento_cidadao, no_sexo_cidadao, nu_cpf_cidadao)
VALUES (1, 'Pessoa fictícia A', '${INE_0}', '1985-01-01', 'Feminino', '${CPF_A}'),
       (2, 'Pessoa fictícia B', '${INE_0}', '1987-01-01', 'Feminino', '${CPF_B}');
INSERT INTO tb_fat_cidadao_pec(co_seq_fat_cidadao_pec, co_cidadao, nu_cpf_cidadao)
VALUES (100, 1, '${CPF_A}');
INSERT INTO tb_dim_procedimento(co_seq_dim_procedimento, co_proced) VALUES (99, '0202100251');
INSERT INTO tb_fat_proced_atend_proced(co_fat_cidadao_pec, co_dim_tempo, co_dim_procedimento) VALUES (100, 20220101, 99);
`);

// 1. C7 controle (HPV molecular 36-60m)
const c7 = pick('busca_ativa', '02');
assert.deepEqual((await evalq(c7)).map((r) => r.no_cidadao), ['Pessoa fictícia B']);
pass('1. C7 controle: HPV molecular entre 36 e 60 meses retém somente a pessoa não atendida.');

// 2. C7 co_cidadao explicito vence CPF conflitante
await db.exec(`UPDATE tb_fat_cidadao_pec SET nu_cpf_cidadao='${CPF_B}' WHERE co_seq_fat_cidadao_pec=100`);
assert.deepEqual((await evalq(c7)).map((r) => r.no_cidadao), ['Pessoa fictícia B']);
pass('2. C7: co_cidadao explícito tem prioridade sobre CPF conflitante.');

// 3. C7 CPF duplicado na mesma equipe nao e atribuido a fato orfao
await db.exec(`
UPDATE tb_ods_cidadaos_vinculados SET nu_cpf_cidadao='${CPF_A}' WHERE co_cidadao=2;
UPDATE tb_fat_cidadao_pec SET co_cidadao=NULL, nu_cpf_cidadao='${CPF_A}' WHERE co_seq_fat_cidadao_pec=100;
`);
assert.equal((await evalq(c7)).length, 2);
pass('3. C7: fato órfão com CPF duplicado na mesma equipe não é atribuído.');

// 4. C7 CPF duplicado ENTRE EQUIPES tambem nao e atribuido (checagem global na ODS)
await db.exec(`UPDATE tb_ods_cidadaos_vinculados SET nu_ine_vinc_equipe='${INE_1}' WHERE co_cidadao=2`);
assert.deepEqual((await evalq(c7)).map((r) => r.no_cidadao), ['Pessoa fictícia A']);
assert.deepEqual((await evalq(c7.replaceAll(`'${INE_0}'`, `'${INE_1}'`))).map((r) => r.no_cidadao), ['Pessoa fictícia B']);
pass('4. C7: fato órfão com CPF duplicado entre equipes não suprime nenhuma das duas pessoas.');

// Prepara dados para C3/C4/C5
await db.exec(`
UPDATE tb_fat_cidadao_pec SET co_cidadao=1, nu_cpf_cidadao='${CPF_A}' WHERE co_seq_fat_cidadao_pec=100;
DELETE FROM tb_ods_cidadaos_vinculados WHERE co_cidadao=2;
INSERT INTO tb_dim_cbo(co_seq_dim_cbo, nu_cbo) VALUES (5, '225142');
INSERT INTO tb_dim_equipe(co_seq_dim_equipe, nu_ine) VALUES (7, '${INE_0}');
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, co_dim_equipe_1, co_dim_tempo_dum, ds_filtro_cids)
VALUES (100, 20260201, 5, 7, 20260101, '|E11|I10|');
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, co_dim_tempo_dum, nu_peso, nu_altura)
SELECT 100, 20260300 + d, 5, 30001231, 70, NULL FROM generate_series(1, 7) d
UNION ALL SELECT 100, 20260300 + d, 5, 30001231, NULL, 165 FROM generate_series(1, 7) d;
`);

const c3 = pick('indicadores_cofinanciamento', '11');
const c4 = pick('indicadores_cofinanciamento', '05');
const c5 = pick('indicadores_cofinanciamento', '13');
const byDay = async () => counts(
  `SELECT count(*) AS n FROM (SELECT co_dim_tempo FROM tb_fat_atendimento_individual GROUP BY co_dim_tempo HAVING bool_or(nu_peso IS NOT NULL) AND bool_or(nu_altura IS NOT NULL)) z`,
  'n',
);

// 5-7. Peso e altura em registros separados no mesmo dia (C3, C4, C5)
for (const [idx, name, q, col] of [[5, 'C3', c3, 'd'], [6, 'C4', c4, 'c'], [7, 'C5', c5, 'c']]) {
  assert.equal(await counts(q, 'den'), 1);
  assert.equal(await counts(q, col), 1);
  assert.equal(await byDay(), 7);
  pass(`${idx}. ${name}: peso e altura em registros separados contam quando no mesmo dia.`);
}

// 8. C3 nao infla 7 registros do mesmo dia em 7 dias
await db.exec(`
DELETE FROM tb_fat_atendimento_individual WHERE co_dim_tempo >= 20260301;
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, co_dim_tempo_dum, nu_peso, nu_altura)
SELECT 100, 20260301, 5, 30001231, 70, 165 FROM generate_series(1, 7);
`);
assert.equal(await counts(c3, 'd'), 0);
assert.equal(await byDay(), 1);
pass('8. C3: sete registros do mesmo dia não equivalem a sete dias.');

// 9-11. Vacinacao nominal (D3 isolada, esquema completo, doses divididas entre 2 registros DW)
await db.exec(`
INSERT INTO tb_cidadao(co_seq_cidadao, dt_nascimento, nu_cpf) VALUES (3, (CURRENT_DATE - interval '10 months')::date, '${CPF_C}');
INSERT INTO tb_fat_cidadao_pec(co_seq_fat_cidadao_pec, co_cidadao, no_cidadao, co_dim_tempo_nascimento)
VALUES (300, 3, 'Criança fictícia C', to_char(CURRENT_DATE - interval '15 months', 'YYYYMMDD')::bigint);
INSERT INTO tb_dim_imunobiologico(co_seq_dim_imunobiologico, nu_identificador) VALUES (1, '42'), (2, '22'), (3, '26');
INSERT INTO tb_dim_dose_imunobiologico(co_seq_dim_dose_imunobiologico, sg_dose_imunobiologico, nu_ordem) VALUES (30, 'D3', 3);
INSERT INTO tb_fat_vacinacao(co_seq_fat_vacinacao, co_fat_cidadao_pec) VALUES (400, 300);
INSERT INTO tb_fat_vacinacao_vacina(co_fat_vacinacao, co_dim_imunobiologico, co_dim_dose_imunobiologico) VALUES (400, 1, 30), (400, 2, 30);
`);

const vacina = pick('imunizacao', '03');
assert.equal((await evalq(vacina)).length, 1);
pass('9. Vacinação nominal: D3 isolada de penta e VIP não completa o esquema.');

await db.exec(`
INSERT INTO tb_dim_dose_imunobiologico(co_seq_dim_dose_imunobiologico, sg_dose_imunobiologico, nu_ordem) VALUES (10, 'D1', 1), (20, 'D2', 2);
INSERT INTO tb_fat_vacinacao_vacina(co_fat_vacinacao, co_dim_imunobiologico, co_dim_dose_imunobiologico)
VALUES (400, 1, 10), (400, 2, 10), (400, 1, 20), (400, 2, 20), (400, 3, 10), (400, 3, 20);
`);
assert.equal((await evalq(vacina)).length, 0);
pass('10. Vacinação nominal: D1/D2/D3 completas no mesmo cadastro retiram a criança da lista.');

await db.exec(`
INSERT INTO tb_fat_cidadao_pec(co_seq_fat_cidadao_pec, co_cidadao, no_cidadao, co_dim_tempo_nascimento)
VALUES (301, 3, 'Criança fictícia C', to_char(CURRENT_DATE - interval '15 months', 'YYYYMMDD')::bigint);
INSERT INTO tb_fat_vacinacao(co_seq_fat_vacinacao, co_fat_cidadao_pec) VALUES (401, 301);
UPDATE tb_fat_vacinacao_vacina SET co_fat_vacinacao=401 WHERE co_dim_dose_imunobiologico=30;
`);
assert.equal((await evalq(vacina)).length, 0);
pass('11. Vacinação nominal: doses completas espalhadas em dois registros DW da mesma criança consolidam sem alerta falso.');

// 12. Esquema basico (imunizacao/02) tambem deduplica por co_cidadao e consolida doses
const esqBasico = pick('imunizacao', '02');
const esqRows = await evalq(esqBasico);
assert.equal(Number(esqRows[0].total_criancas_coorte), 1);
assert.equal(Number(esqRows[0].criancas_esquema_completo), 1);
pass('12. Vacinação esquema básico: deduplica criança e consolida doses entre dois registros DW.');

// 13-14. C5 nominal em conflito de CPF: sinaliza CONFLITO e bloqueia resultados conclusivos
await db.exec(`
UPDATE tb_ods_cidadaos_vinculados SET nu_cpf_cidadao='${CPF_DUP}';
INSERT INTO tb_ods_cidadaos_vinculados(co_cidadao, nu_cpf_cidadao, nu_ine_vinc_equipe)
VALUES (2, '${CPF_DUP}', '${INE_0}');
`);
const nominal = pick('indicadores_cofinanciamento', '12');
const conflito = await evalq(nominal);
assert.match(conflito.find((r) => r.item === 'vinculado (INE)').resultado, /CONFLITO/);
pass('13. C5 nominal: CPF duplicado retorna CONFLITO em vez de exceção SQL.');

await db.exec(`
DELETE FROM tb_fat_atendimento_individual WHERE co_dim_tempo >= 20260301;
INSERT INTO tb_fat_cidadao_pec(co_seq_fat_cidadao_pec, co_cidadao) VALUES (200, 2);
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, nu_peso, nu_altura)
VALUES (100, 20260301, 5, 70, NULL), (200, 20260301, 5, NULL, 165);
`);
assert.match((await evalq(nominal)).find((r) => r.item.startsWith('(C)')).resultado, /INDETERMINADO/);
assert.match((await evalq(nominal)).find((r) => r.item.startsWith('(A)')).resultado, /INDETERMINADO/);
pass('14. C5 nominal: peso de A + altura de B no mesmo dia retorna INDETERMINADO (não SIM).');

// 15. C5 agregado nao mistura peso de A com altura de B
assert.equal(await counts(c5, 'c'), 0);
pass('15. C5 agregado: peso de A e altura de B não pontuam como se fossem da mesma pessoa.');

// 16. C3, C4 e C5 agregados rejeitam fato orfao com CPF duplicado entre equipes
await db.exec(`
UPDATE tb_ods_cidadaos_vinculados SET nu_ine_vinc_equipe='${INE_1}' WHERE co_cidadao=2;
INSERT INTO tb_fat_cidadao_pec(co_seq_fat_cidadao_pec, co_cidadao, nu_cpf_cidadao) VALUES (500, NULL, '${CPF_DUP}');
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, nu_peso, nu_altura)
VALUES (500, 20260302, 5, 70, 165);
`);
assert.equal(await counts(c5, 'c'), 0);
assert.equal(await counts(c4, 'c'), 0);
pass('16. C4 e C5 agregados: fato órfão com CPF duplicado entre equipes não pontua no recorte.');

await db.exec(`
INSERT INTO tb_fat_atendimento_individual(co_fat_cidadao_pec, co_dim_tempo, co_dim_cbo_1, co_dim_tempo_dum, nu_peso, nu_altura)
SELECT 500, 20260310 + d, 5, 30001231, 70, 165 FROM generate_series(1, 7) d;
`);
assert.equal(await counts(c3, 'd'), 0);
pass('17. C3 agregado: fatos órfãos com CPF duplicado entre equipes não pontuam no recorte.');

await db.close();
console.log('TODOS OS 17 CENÁRIOS SINTÉTICOS PGLITE PASSARAM!');
