"""Gera os arquivos de dados do site a partir das fontes oficiais baixadas.
Uso: python -I build.py <pasta_scratch> <pasta_site>
"""
import json, re, sys, os, unicodedata, importlib.util
import openpyxl

S, SITE = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('regras', os.path.join(S, 'regras.py'))
rg = importlib.util.module_from_spec(spec); spec.loader.exec_module(rg)

dig = lambda c: re.sub(r'\D', '', c)
def limpa(d):
    d = re.sub(r'<[^>]+>', '', d or '')
    return re.sub(r'\s+', ' ', re.sub(r'^[\s\-–]+', '', d)).strip().rstrip(':').strip()

# ---------- NCM (Siscomex) ----------
sx = json.load(open(os.path.join(S, 'oficial', 'ncm_siscomex.json'), encoding='utf-8-sig'))
nos = {}
for n in sx['Nomenclaturas']:
    if n['Data_Fim'] != '31/12/9999':
        continue
    nos[dig(n['Codigo'])] = limpa(n['Descricao'])
folhas = sorted(c for c in nos if len(c) == 8)

# ---------- regras dos anexos ----------
regras = []
for i, (anx, item, desc, inc, exc, ress) in enumerate(rg.R):
    regras.append({'a': anx, 'i': item, 'd': desc, 'inc': [dig(c) for c in inc], 'exc': [dig(c) for c in exc], 'r': ress, 'raw': inc, 'rawexc': exc})

def casa(codigo, rgr):
    melhor = 0
    for p in rgr['inc']:
        if codigo.startswith(p):
            melhor = max(melhor, len(p))
    if not melhor:
        return 0
    if any(codigo.startswith(e) for e in rgr['exc']):
        return 0
    return melhor

def enquadra(codigo, tipo):
    hits = []
    for idx, rgr in enumerate(regras):
        info = rg.ANEXOS[rgr['a']]
        if tipo == 'NCM' and rgr['inc'] and rgr['raw'][0].startswith('1.'):
            continue  # regra de NBS
        if tipo == 'NBS' and not (rgr['raw'] and rgr['raw'][0].startswith('1.')):
            continue
        cod = codigo
        if tipo == 'NBS':
            # códigos NBS na lei: "1.2301.11.00" -> dígitos 123011100; na lista oficial: 123011100
            pass
        n = casa(cod, rgr)
        if n:
            hits.append((idx, n))
    # ressalvas (ex.: Anexo VII ressalva produtos do Anexo I)
    anexos = {regras[i]['a'] for i, _ in hits}
    hits = [(i, n) for i, n in hits if not (set(regras[i]['r']) & anexos)]
    hits.sort(key=lambda h: (-rg.ANEXOS[regras[h[0]]['a']]['red'], -h[1]))
    return [i for i, _ in hits]

IS = [{'d': d, 'inc': [dig(c) for c in inc], 'exc': [dig(c) for c in exc], 'obs': obs} for d, inc, exc, obs in rg.IS]
def seletivo(c):
    for k, s in enumerate(IS):
        if any(c.startswith(p) for p in s['inc']) and not any(c.startswith(e) for e in s['exc']):
            return k
    return -1

ncm_saida = []
cont = {'zero': 0, 'reduz': 0, 'is': 0}
for c in folhas:
    m = enquadra(c, 'NCM')
    k = seletivo(c)
    reg = [c, m]
    if k >= 0:
        reg.append(k); cont['is'] += 1
    if m:
        if rg.ANEXOS[regras[m[0]]['a']]['red'] == 100: cont['zero'] += 1
        else: cont['reduz'] += 1
    ncm_saida.append(reg)

# nós intermediários usados na descrição (capítulo, posição, subposições)
hier = {c: d for c, d in nos.items()}

# ---------- NBS ----------
nbs = json.load(open(os.path.join(S, 'dados', 'nbs_lista.json'), encoding='utf-8'))
nbs_saida = []
for n in nbs:
    c = n['codigo']
    nbs_saida.append([c, limpa(n['descricao']), enquadra(c, 'NBS')])

# ---------- cClassTrib (API oficial + planilha IT 2025.002 v1.71) ----------
classes = json.load(open(os.path.join(S, 'dados', 'classes.json'), encoding='utf-8'))
wb = openpyxl.load_workbook(os.path.join(S, 'oficial', 'cclasstrib.xlsx'), read_only=True, data_only=True)
linhas = list(wb.worksheets[0].iter_rows(values_only=True))
h = linhas[0]
ix = {k: h.index(k) for k in ('CST-IBS/CBS', 'Descrição CST-IBS/CBS', 'cClassTrib', 'LC 214/25', 'ANEXO')}
planilha = {str(r[ix['cClassTrib']]): r for r in linhas[1:] if r[ix['cClassTrib']]}
cls_saida = []
for c in classes:
    p = planilha.get(c['codigo'])
    cls_saida.append({
        'c': c['codigo'],
        'cst': str(p[ix['CST-IBS/CBS']]) if p else c['codigo'][:3],
        'cstd': (p[ix['Descrição CST-IBS/CBS']] if p else c['descricaoTratamentoTributario']),
        'n': c['descricao'], 't': c['descricaoTratamentoTributario'],
        'rc': c['percentualReducaoCbs'], 'ri': c['percentualReducaoIbsUf'],
        'nom': c['nomenclatura'], 'lc': (p[ix['LC 214/25']] if p else '') or '',
    })

anexos_saida = {k: {'t': v['titulo'], 'c': v['cclass'], 'r': v['red'], 'v': list(v.get('variante') or [])} for k, v in rg.ANEXOS.items()}
qtd = [0] * len(regras)
for it in ncm_saida:
    for k in it[1]: qtd[k] += 1
for it in nbs_saida:
    for k in it[2]: qtd[k] += 1
# [anexo, item, descrição, códigos (como na lei), exceções, qtd. de códigos vigentes enquadrados]
regras_saida = [[x['a'], x['i'], x['d'], x['raw'], x['rawexc'], qtd[k]] for k, x in enumerate(regras)]
is_qtd = [0] * len(IS)
for it in ncm_saida:
    if len(it) > 2: is_qtd[it[2]] += 1

meta = {
    'ncm_ato': sx['Ato'], 'ncm_vig': sx['Data_Ultima_Atualizacao_NCM'],
    'tabela_cclass': 'IT 2025.002 v1.71 (30/10/2026)', 'lc': 'LC 214/2025 — texto compilado (Planalto), com alterações da LC 227/2026',
    'gerado': '2026-12-10', 'qtd_ncm': len(ncm_saida), 'qtd_nbs': len(nbs_saida), **cont,
}

os.makedirs(os.path.join(SITE, 'dados'), exist_ok=True)
def grava(nome, var, obj):
    with open(os.path.join(SITE, 'dados', nome), 'w', encoding='utf-8') as f:
        f.write('window.' + var + '=' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + ';\n')
grava('ncm.js', 'DADOS_NCM', {'hier': hier, 'itens': ncm_saida})
grava('nbs.js', 'DADOS_NBS', nbs_saida)
grava('regras.js', 'DADOS_REGRAS', {'anexos': anexos_saida, 'regras': regras_saida, 'is': [[s['d'], s['obs'], rg.IS[k][1], rg.IS[k][2], is_qtd[k]] for k, s in enumerate(IS)], 'is_ressalva': rg.IS_RESSALVA, 'classes': cls_saida, 'meta': meta})
print(json.dumps(meta, ensure_ascii=False, indent=1))
for f in os.listdir(os.path.join(SITE, 'dados')):
    print(f, os.path.getsize(os.path.join(SITE, 'dados', f)))
