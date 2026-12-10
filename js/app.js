/* Consulta NCM / NBS na Reforma Tributária — Ability
   Todos os dados ficam em /dados (gerados pelas ferramentas em /ferramentas a partir das fontes oficiais).
   Não há servidor: a busca roda no navegador. */
(function () {
  'use strict';

  var RG = window.DADOS_REGRAS, NCM = window.DADOS_NCM, NBS = window.DADOS_NBS;
  var ANX = RG.anexos, REG = RG.regras;
  var CLS = {}; RG.classes.forEach(function (c) { CLS[c.c] = c; });

  // alíquota de referência da CBS de 2027 (Calculadora oficial — dados abertos); editável no simulador
  var REF_CBS = 11.3;

  /* ---------------- utilitários ---------------- */
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function norm(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function soDig(s) { return String(s || '').replace(/\D/g, ''); }
  function fmtNcm(c) { return c.length === 8 ? c.slice(0, 4) + '.' + c.slice(4, 6) + '.' + c.slice(6) : c; }
  function fmtNcmParcial(c) {
    if (c.length <= 2) return c;
    if (c.length <= 4) return c.slice(0, 2) + '.' + c.slice(2);
    if (c.length <= 6) return c.slice(0, 4) + '.' + c.slice(4);
    return c.slice(0, 4) + '.' + c.slice(4, 6) + '.' + c.slice(6);
  }
  function fmtNbs(c) { return c.length === 9 ? c[0] + '.' + c.slice(1, 5) + '.' + c.slice(5, 7) + '.' + c.slice(7) : c; }
  function pct(v, casas) {
    if (v == null || isNaN(v)) return '—';
    return v.toLocaleString('pt-BR', { minimumFractionDigits: casas == null ? 2 : casas, maximumFractionDigits: casas == null ? 2 : casas }) + '%';
  }
  function brl(v) { return v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }); }
  function numBR(s) { var t = String(s || '').trim().replace(/\s|R\$/g, ''); if (t.indexOf(',') >= 0) t = t.replace(/\./g, '').replace(',', '.'); var n = parseFloat(t); return isNaN(n) ? 0 : n; }
  function nomeAnexo(k) { return /^Art/.test(k) ? 'LC 214/2025, ' + k.replace('Art.', 'art.') : 'Anexo ' + k; }

  /* ---------------- tema e menu ---------------- */
  function aplicaRotuloTema() {
    var escuro = document.documentElement.getAttribute('data-tema') === 'escuro';
    $('#rotTema').textContent = escuro ? 'Mudar para tema claro' : 'Mudar para tema escuro';
  }
  $('#btnTema').addEventListener('click', function () {
    var escuro = document.documentElement.getAttribute('data-tema') === 'escuro';
    if (escuro) document.documentElement.removeAttribute('data-tema'); else document.documentElement.setAttribute('data-tema', 'escuro');
    localStorage.setItem('ability-tema', escuro ? 'claro' : 'escuro');
    aplicaRotuloTema();
  });
  aplicaRotuloTema();

  $('#btnMenu').addEventListener('click', function () {
    var aberto = document.body.classList.toggle('menu-aberto');
    $('#btnMenu').setAttribute('aria-expanded', String(aberto));
  });

  /* ---------------- índices de busca ---------------- */
  var idxNcm = null, idxNbs = null, mapaNcm = {}, mapaNbs = {};
  NCM.itens.forEach(function (it) { mapaNcm[it[0]] = it; });
  NBS.forEach(function (it) { mapaNbs[it[0]] = it; });

  function trilhaNcm(c) {
    var out = [];
    [2, 4, 5, 6, 7, 8].forEach(function (n) {
      var p = c.slice(0, n);
      if (NCM.hier[p] && (!out.length || out[out.length - 1][0] !== p)) out.push([p, NCM.hier[p]]);
    });
    return out;
  }
  function tituloNcm(c) {
    var d = NCM.hier[c] || '';
    var generico = function (s) { return /^(outr[oa]s?|outros?:?)$/i.test(s.trim()) || s.length < 14; };
    if (generico(d)) {
      var t = trilhaNcm(c).slice(0, -1).reverse();
      for (var i = 0; i < t.length; i++) {
        if (!/^(outr[oa]s?)$/i.test(t[i][1].trim())) return t[i][1] + ' › ' + d;
      }
    }
    return d;
  }
  function montaIdxNcm() {
    if (idxNcm) return;
    idxNcm = NCM.itens.map(function (it) {
      var c = it[0];
      var txt = trilhaNcm(c).map(function (x) { return x[1]; }).join(' ');
      var extra = it[1].map(function (k) { return REG[k][2]; }).join(' ');
      return { c: c, folha: norm(NCM.hier[c] || ''), txt: norm(txt), extra: norm(extra) };
    });
  }
  function montaIdxNbs() {
    if (idxNbs) return;
    idxNbs = NBS.map(function (it) {
      var extra = it[2].map(function (k) { return REG[k][2]; }).join(' ');
      return { c: it[0], folha: norm(it[1]), txt: norm(it[1]), extra: norm(extra) };
    });
  }
  // sinônimos de uso comum que não aparecem no texto da NCM
  var SINONIMOS = { sabonete: 'sabo toucador', sabonetes: 'sabo toucador', 'pasta de dente': 'dentifricio', 'creme dental': 'dentifricio', 'agua sanitaria': 'agua sanitaria', fralda: 'fralda', absorvente: 'absorvente' };

  function buscaTexto(idx, q, pesoExtra) {
    var nq = norm(q).trim();
    Object.keys(SINONIMOS).forEach(function (k) { if (nq === k) nq = SINONIMOS[k]; });
    var tokens = nq.split(/[^a-z0-9]+/).filter(function (t) { return t.length >= 2; })
      .map(function (t) { return t.length > 4 ? t.replace(/(oes|aes|es|s)$/, '') : t; }); // singular simples
    if (!tokens.length) return [];
    var res = [];
    idx.forEach(function (e) {
      var ok = true, pts = 0;
      for (var i = 0; i < tokens.length; i++) {
        var t = tokens[i];
        var naFolha = e.folha.indexOf(t) >= 0, noTxt = e.txt.indexOf(t) >= 0, noExtra = e.extra.indexOf(t) >= 0;
        if (!naFolha && !noTxt && !noExtra) { ok = false; break; }
        pts += naFolha ? 6 : noTxt ? 3 : 2;
        if (new RegExp('\\b' + t).test(e.txt)) pts += 2;
      }
      if (ok) res.push({ c: e.c, p: pts, r: pesoExtra ? pesoExtra(e.c) : 0 });
    });
    // empate: primeiro o que tem benefício maior (ex.: feijão da cesta básica antes do feijão para semeadura)
    res.sort(function (a, b) { return b.p - a.p || b.r - a.r || (a.c < b.c ? -1 : 1); });
    return res.map(function (r) { return r.c; });
  }

  /* ---------------- enquadramento ---------------- */
  function enquadramentos(regras) {
    return regras.map(function (k) {
      var r = REG[k], a = ANX[r[0]];
      return { anexo: r[0], item: r[1], desc: r[2], titulo: a.t, cclass: a.c, red: a.r, variante: a.v };
    });
  }
  function classe(cclass) { return CLS[cclass] || { c: cclass, cst: cclass.slice(0, 3), cstd: '', n: '' }; }
  function tagReducao(red) {
    if (red === 100) return '<span class="tag zero">Alíquota zero</span>';
    if (red > 0) return '<span class="tag reduz">Redução de ' + red + '%</span>';
    return '<span class="tag integral">Tributação integral</span>';
  }
  function tagsItem(regras, isIdx) {
    var e = enquadramentos(regras);
    var h = e.length ? tagReducao(e[0].red) : tagReducao(0);
    if (e.length && /^Art\. 133/.test(e[0].anexo)) h = '<span class="tag cond">Redução condicionada</span>';
    if (isIdx != null && isIdx >= 0) h += '<span class="tag is">Imposto Seletivo</span>';
    return '<span class="tags">' + h + '</span>';
  }

  // alíquotas de 2026 a 2033 para uma redução (em %)
  function tabelaAnos(red, ehIS) {
    var f = 1 - red / 100;
    var cbs27 = (REF_CBS - 0.1) * f, ibs27 = 0.1 * f;
    var lin = [
      ['2026', pct(0.9 * f), pct(0.1 * f), 'Integral', 'Ano de teste (arts. 343, 346 e 348): recolhimento dispensado para quem cumprir as obrigações acessórias; se recolhido, compensa com PIS/Cofins. Não se aplica ao Simples Nacional.'],
      ['2027 e 2028', pct(cbs27), pct(ibs27), 'Integral', 'CBS: referência de ' + pct(REF_CBS, 1) + ' − 0,1 p.p.' + (red ? ', com redução de ' + red + '%' : '') + ' (art. 347). IBS: 0,05% estadual + 0,05% municipal (art. 344). PIS e Cofins extintos.' + (ehIS ? ' Imposto Seletivo passa a incidir.' : '')],
      ['2029', 'Referência' + (red ? ' −' + red + '%' : ''), 'A fixar' + (red ? ' −' + red + '%' : ''), '90%', 'ICMS e ISS reduzidos a 90% das alíquotas; IBS cresce na mesma proporção.'],
      ['2030', 'Referência' + (red ? ' −' + red + '%' : ''), 'A fixar' + (red ? ' −' + red + '%' : ''), '80%', ''],
      ['2031', 'Referência' + (red ? ' −' + red + '%' : ''), 'A fixar' + (red ? ' −' + red + '%' : ''), '70%', ''],
      ['2032', 'Referência' + (red ? ' −' + red + '%' : ''), 'A fixar' + (red ? ' −' + red + '%' : ''), '60%', ''],
      ['2033', 'Referência' + (red ? ' −' + red + '%' : ''), 'Integral' + (red ? ' −' + red + '%' : ''), 'Extintos', 'ICMS e ISS deixam de existir.'],
    ];
    if (red === 100) lin.forEach(function (l, i) { if (i > 0) { l[1] = pct(0); l[2] = pct(0); } });
    return '<div class="tabela-wrap"><table class="tabela cards"><thead><tr><th>Ano</th><th>CBS</th><th>IBS</th><th>ICMS / ISS</th><th>Observação</th></tr></thead><tbody>' +
      lin.map(function (l) { return '<tr><td class="m titulo-card">' + l[0] + '</td><td class="n" data-l="CBS">' + l[1] + '</td><td class="n" data-l="IBS">' + l[2] + '</td><td data-l="ICMS / ISS">' + l[3] + '</td><td class="obs">' + (l[4] ? '<small>' + esc(l[4]) + '</small>' : '') + '</td></tr>'; }).join('') +
      '</tbody></table></div>' +
      '<p class="dica">As alíquotas de referência de 2029 em diante ainda serão fixadas por resolução do Senado Federal. "Referência" e "A fixar" indicam que o percentual ainda não foi publicado; a redução do produto continua valendo sobre ele. A redução de ICMS e ISS segue o art. 128 do ADCT (EC 132/2023).</p>';
  }

  function blocoEnquadramentos(e) {
    if (!e.length) {
      var cl = classe('000001');
      return '<div class="enq principal"><div class="enq-topo"><b>Nenhum anexo ou redução específica encontrada</b>' + tagReducao(0) + '</div>' +
        '<p>O código não aparece nas listas de redução ou alíquota zero da LC 214/2025. A regra geral é a tributação integral.</p>' +
        '<div class="meta"><span>CST <strong>' + esc(cl.cst) + '</strong> — ' + esc(cl.cstd) + '</span><span>cClassTrib <strong>000001</strong> — ' + esc(cl.n) + '</span></div></div>';
    }
    return e.map(function (x, i) {
      var cl = classe(x.cclass);
      var cond = /^Art\. 133/.test(x.anexo);
      var h = '<div class="enq' + (i === 0 ? ' principal' : '') + '">' +
        '<div class="enq-topo"><b>' + esc(nomeAnexo(x.anexo)) + (/^Art/.test(x.anexo) ? '' : ', item ' + esc(x.item)) + ' — ' + esc(x.titulo) + '</b>' + (cond ? '<span class="tag cond">Condicionada · −60%</span>' : tagReducao(x.red)) + '</div>' +
        '<p>' + esc(x.desc) + '</p>' +
        '<div class="meta"><span>CST <strong>' + esc(cl.cst) + '</strong> — ' + esc(cl.cstd) + '</span><span>cClassTrib <strong>' + esc(x.cclass) + '</strong></span><span>Redução CBS/IBS: <strong>' + x.red + '%</strong></span></div>';
      if (x.variante && x.variante.length) h += '<div class="var">Variante: cClassTrib <b>' + esc(x.variante[0]) + '</b> — ' + esc(x.variante[1]) + '.</div>';
      return h + '</div>';
    }).join('');
  }

  /* ---------------- telas de resultado ---------------- */
  var ultimaBusca = { ncm: '', nbs: '' };

  function listaHtml(tipo, codigos, q) {
    var LIM = 80;
    if (!codigos.length) return '<div class="vazio">Nada encontrado para <b>' + esc(q) + '</b>. Confira o código ou tente outra palavra.</div>';
    var h = '<div class="lista-cab"><span>' + codigos.length.toLocaleString('pt-BR') + ' resultado' + (codigos.length > 1 ? 's' : '') + ' para <b>' + esc(q) + '</b></span>' +
      (codigos.length > LIM ? '<span>mostrando os ' + LIM + ' primeiros — refine a busca</span>' : '') + '</div><div class="lista">';
    codigos.slice(0, LIM).forEach(function (c) {
      if (tipo === 'ncm') {
        var it = mapaNcm[c], t = trilhaNcm(c);
        h += '<button class="linha" data-cod="' + c + '"><span class="cod">' + fmtNcm(c) + '</span><span class="txt"><b>' + esc(tituloNcm(c)) + '</b><small>' + esc(t[0] ? 'Cap. ' + t[0][0] + ' — ' + t[0][1] : '') + '</small></span>' + tagsItem(it[1], it[2]) + '</button>';
      } else {
        var n = mapaNbs[c];
        h += '<button class="linha" data-cod="' + c + '"><span class="cod">' + fmtNbs(c) + '</span><span class="txt"><b>' + esc(n[1]) + '</b></span>' + tagsItem(n[2]) + '</button>';
      }
    });
    return h + '</div>';
  }

  function detalheNcm(c) {
    var it = mapaNcm[c];
    if (!it) return '<div class="vazio">O NCM <b>' + fmtNcm(c) + '</b> não está na tabela vigente (' + esc(RG.meta.ncm_ato) + '). Confira se o código está correto ou se foi alterado.</div>';
    var e = enquadramentos(it[1]), isI = it[2];
    var red = e.length ? e[0].red : 0;
    if (e.length && /^Art\. 133/.test(e[0].anexo)) red = e.length > 1 && !/^Art\. 133/.test(e[1].anexo) ? e[1].red : 0;
    var cl = classe(e.length ? e[0].cclass : '000001');
    var t = trilhaNcm(c);
    var h = '<div class="detalhe">' +
      '<div class="det-cab"><div><div class="cod-grande">' + fmtNcm(c) + '</div><h2>' + esc(tituloNcm(c)) + '</h2></div>' + tagsItem(it[1], isI) + '</div>' +
      '<div class="cartao"><h3 class="secao">Onde fica na tabela NCM</h3><ul class="trilha">' +
      t.map(function (x) { return '<li><code>' + fmtNcmParcial(x[0]) + '</code><span>' + esc(x[1]) + '</span></li>'; }).join('') + '</ul></div>' +
      '<div class="resumo">' +
      '<div class="num destaque"><span>Tratamento</span><b>' + (red === 100 ? 'Alíquota zero' : red ? '−' + red + '%' : 'Integral') + '</b><small>' + (e.length ? esc(nomeAnexo(e[0].anexo)) : 'Regra geral') + '</small></div>' +
      '<div class="num"><span>CST</span><b>' + esc(cl.cst) + '</b><small>' + esc(cl.cstd) + '</small></div>' +
      '<div class="num"><span>cClassTrib</span><b>' + esc(cl.c) + '</b><small>' + esc((cl.n || '').slice(0, 60)) + '</small></div>' +
      '<div class="num"><span>CBS + IBS em 2027</span><b>' + pct(((REF_CBS - 0.1) + 0.1) * (1 - red / 100)) + '</b><small>sobre o valor da operação</small></div>' +
      '</div>';
    if (isI != null && isI >= 0) {
      var s = RG.is[isI];
      h += '<div class="nota is"><b>Imposto Seletivo (Anexo XVII da LC 214/2025):</b> ' + esc(s[0]) + '. ' + esc(s[1]) + (isI <= 3 ? ' ' + esc(RG.is_ressalva) : '') + ' Incide a partir de 2027.</div>';
    }
    h += '<h3 class="secao">Enquadramento na LC 214/2025</h3>' + blocoEnquadramentos(e);
    if (e.length > 1) h += '<p class="dica">Mais de um enquadramento possível: o primeiro (destacado) é o mais favorável. Os demais dependem de condições do próprio item, como destinação, uso ou requisitos da legislação específica.</p>';
    h += '<h3 class="secao">Alíquotas de 2026 a 2033</h3>' + tabelaAnos(red, isI != null && isI >= 0);
    return h + '</div>';
  }

  function detalheNbs(c) {
    var n = mapaNbs[c];
    if (!n) return '<div class="vazio">A NBS <b>' + fmtNbs(c) + '</b> não está na lista vigente da Receita Federal.</div>';
    var e = enquadramentos(n[2]);
    var red = e.length ? e[0].red : 0;
    var cl = classe(e.length ? e[0].cclass : '000001');
    var usadas = {}; Object.keys(ANX).forEach(function (k) { usadas[ANX[k].c] = 1; });
    var outras = RG.classes.filter(function (x) { return (x.cst === '200' || x.cst === '011') && /NBS/.test(x.nom) && x.rc > 0 && !usadas[x.c]; });
    var h = '<div class="detalhe">' +
      '<div class="det-cab"><div><div class="cod-grande">' + fmtNbs(c) + '</div><h2>' + esc(n[1]) + '</h2></div>' + tagsItem(n[2]) + '</div>' +
      '<div class="resumo">' +
      '<div class="num destaque"><span>Tratamento</span><b>' + (red === 100 ? 'Alíquota zero' : red ? '−' + red + '%' : 'Integral') + '</b><small>' + (e.length ? esc(nomeAnexo(e[0].anexo)) : 'Regra geral, salvo atividade abaixo') + '</small></div>' +
      '<div class="num"><span>CST</span><b>' + esc(cl.cst) + '</b><small>' + esc(cl.cstd) + '</small></div>' +
      '<div class="num"><span>cClassTrib</span><b>' + esc(cl.c) + '</b><small>' + esc((cl.n || '').slice(0, 60)) + '</small></div>' +
      '<div class="num"><span>CBS + IBS em 2027</span><b>' + pct(REF_CBS * (1 - red / 100)) + '</b><small>sobre o valor da operação</small></div>' +
      '</div>' +
      '<h3 class="secao">Enquadramento nos anexos da LC 214/2025</h3>' + blocoEnquadramentos(e) +
      '<h3 class="secao">Outras reduções para serviços (dependem da atividade ou do prestador)</h3>' +
      '<p class="dica" style="margin-top:0">Estas classificações não dependem só da NBS: valem conforme quem presta o serviço ou a atividade exercida, por exemplo profissões intelectuais com conselho profissional, hotelaria ou bares e restaurantes. Verifique se o seu caso se enquadra.</p>' +
      '<div class="tabela-wrap"><table class="tabela cards"><thead><tr><th>cClassTrib</th><th>CST</th><th>Descrição</th><th>Redução</th></tr></thead><tbody>' +
      outras.map(function (x) { return '<tr><td class="m titulo-card">' + x.c + '</td><td class="m" data-l="CST">' + x.cst + '</td><td class="desc">' + esc(x.n) + (x.lc ? '<small>' + esc(x.lc) + '</small>' : '') + '</td><td class="n" data-l="Redução">' + (x.rc === 100 ? 'Zero' : x.rc + '%') + (x.ri !== x.rc ? '<small>IBS ' + x.ri + '%</small>' : '') + '</td></tr>'; }).join('') +
      '</tbody></table></div>' +
      '<h3 class="secao">Alíquotas de 2026 a 2033</h3>' + tabelaAnos(red, false);
    return h + '</div>';
  }

  function render(tipo, html, comVoltar) {
    var el = $('#res-' + tipo);
    el.innerHTML = (comVoltar && ultimaBusca[tipo] ? '<button class="voltar" data-voltar="' + tipo + '">← Voltar à lista</button>' : '') + html;
  }

  function buscar(tipo, q, empurrarHistorico) {
    q = (q || '').trim();
    if (!q) return;
    var d = soDig(q), soCodigo = /^[\d.\s\-\/]+$/.test(q);
    var cods;
    if (tipo === 'ncm') {
      if (soCodigo && d.length === 8) return abrir('ncm', d, empurrarHistorico);
      montaIdxNcm();
      cods = soCodigo ? NCM.itens.filter(function (it) { return it[0].indexOf(d) === 0; }).map(function (it) { return it[0]; }) : buscaTexto(idxNcm, q, function (c) {
        var e = mapaNcm[c][1]; if (!e.length) return 0;
        var r = REG[e[0]], a = ANX[r[0]];
        return a.r + (/sementeira|semeadura/i.test(NCM.hier[c] || '') ? -50 : 0);
      });
    } else {
      if (soCodigo && d.length === 9) return abrir('nbs', d, empurrarHistorico);
      montaIdxNbs();
      cods = soCodigo ? NBS.filter(function (it) { return it[0].indexOf(d) === 0; }).map(function (it) { return it[0]; }) : buscaTexto(idxNbs, q);
    }
    if (cods.length === 1) { ultimaBusca[tipo] = ''; return abrir(tipo, cods[0], empurrarHistorico); }
    ultimaBusca[tipo] = q;
    render(tipo, listaHtml(tipo, cods, q));
    if (empurrarHistorico !== false) history.replaceState(null, '', '#' + tipo + '?q=' + encodeURIComponent(q));
  }

  function abrir(tipo, c, empurrarHistorico) {
    render(tipo, tipo === 'ncm' ? detalheNcm(c) : detalheNbs(c), true);
    var alvo = '#' + tipo + '/' + c;
    if (empurrarHistorico !== false && location.hash !== alvo) history.pushState(null, '', alvo);
    $('#res-' + tipo).scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  $$('form.busca[data-tipo]').forEach(function (f) {
    f.addEventListener('submit', function (ev) { ev.preventDefault(); buscar(f.dataset.tipo, f.q.value); });
  });
  $$('.exemplos').forEach(function (box) {
    box.addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      var f = $('form.busca[data-tipo="' + box.dataset.tipo + '"]');
      f.q.value = b.textContent; buscar(box.dataset.tipo, b.textContent);
    });
  });
  ['ncm', 'nbs'].forEach(function (tipo) {
    $('#res-' + tipo).addEventListener('click', function (ev) {
      var l = ev.target.closest('.linha'); if (l) return abrir(tipo, l.dataset.cod);
      var v = ev.target.closest('[data-voltar]');
      if (v) { var q = ultimaBusca[tipo]; buscar(tipo, q, false); history.pushState(null, '', '#' + tipo + '?q=' + encodeURIComponent(q)); }
    });
  });

  /* ---------------- abas e rotas ---------------- */
  function mostraAba(aba) {
    $$('.aba').forEach(function (s) { s.hidden = s.id !== 'aba-' + aba; });
    $$('a[data-aba]').forEach(function (a) { var on = a.dataset.aba === aba; a.classList.toggle('ativo', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    document.body.classList.remove('menu-aberto');
    $('#btnMenu').setAttribute('aria-expanded', 'false');
    if (aba === 'tabela') montaTabela();
    if (aba === 'simular') simular();
    if (aba === 'preco') calculaPreco();
    if (aba === 'beneficios') montaBenef();
  }
  function rota() {
    var h = decodeURIComponent(location.hash.replace(/^#/, ''));
    var m = h.match(/^(ncm|nbs|beneficios|simular|preco|tabela)(?:\/(\d+))?(?:\?q=(.*))?$/);
    if (!m) { mostraAba('ncm'); return; }
    mostraAba(m[1]);
    if (m[2]) {
      var f = $('form.busca[data-tipo="' + m[1] + '"]'); if (f && !f.q.value) f.q.value = m[1] === 'ncm' ? fmtNcm(m[2]) : fmtNbs(m[2]);
      abrir(m[1], m[2], false);
    } else if (m[3]) {
      var f2 = $('form.busca[data-tipo="' + m[1] + '"]'); if (f2) f2.q.value = m[3];
      buscar(m[1], m[3], false);
    } else if (m[1] === 'ncm' || m[1] === 'nbs') {
      $('#res-' + m[1]).innerHTML = '';
    }
  }
  window.addEventListener('popstate', rota);
  $$('a[data-aba]').forEach(function (a) {
    a.addEventListener('click', function (ev) { ev.preventDefault(); history.pushState(null, '', '#' + a.dataset.aba); rota(); window.scrollTo(0, 0); });
  });
  $('.marca').addEventListener('click', function (ev) { ev.preventDefault(); history.pushState(null, '', '#ncm'); rota(); window.scrollTo(0, 0); });

  /* ---------------- tabela cClassTrib ---------------- */
  var tabelaPronta = false;
  function montaTabela(filtro) {
    if (tabelaPronta && filtro == null) return;
    tabelaPronta = true;
    var f = norm(filtro || '');
    var linhas = RG.classes.filter(function (x) { return !f || norm(x.c + ' ' + x.cst + ' ' + x.n + ' ' + x.t + ' ' + x.cstd).indexOf(f) >= 0; });
    $('#tabCclass tbody').innerHTML = linhas.map(function (x) {
      return '<tr><td class="m titulo-card">' + x.c + '</td><td class="m" data-l="CST">' + x.cst + '</td><td class="desc">' + esc(x.n) + '<small>' + esc(x.cstd) + (x.lc ? ' · ' + esc(x.lc) : '') + '</small></td>' +
        '<td class="n" data-l="Redução CBS">' + (x.rc ? x.rc + '%' : '—') + '</td><td class="n" data-l="Redução IBS">' + (x.ri ? x.ri + '%' : '—') + '</td><td data-l="Nomenclatura">' + esc(x.nom || '') + '</td></tr>';
    }).join('') || '<tr><td colspan="6">Nenhuma classificação encontrada.</td></tr>';
  }
  $('#buscaTabela').addEventListener('submit', function (ev) { ev.preventDefault(); });
  $('#buscaTabela').q.addEventListener('input', function (ev) { montaTabela(ev.target.value); });

  /* ---------------- simulação 2026 × 2027 ---------------- */
  var form = $('#formSim');
  function reducaoDoCodigo(cod) {
    var d = soDig(cod);
    if (d.length === 8 && mapaNcm[d]) {
      var e = enquadramentos(mapaNcm[d][1]).filter(function (x) { return !/^Art\. 133/.test(x.anexo); });
      var tit = tituloNcm(d); if (tit.length > 90) tit = '…' + tit.slice(-80);
      return { red: e.length ? e[0].red : 0, txt: 'NCM ' + fmtNcm(d) + ' — ' + tit + (e.length ? ' (' + nomeAnexo(e[0].anexo) + ')' : ' (tributação integral)') };
    }
    if (d.length === 9 && mapaNbs[d]) {
      var e2 = enquadramentos(mapaNbs[d][2]);
      return { red: e2.length ? e2[0].red : 0, txt: 'NBS ' + fmtNbs(d) + ' — ' + mapaNbs[d][1] + (e2.length ? ' (' + nomeAnexo(e2[0].anexo) + ')' : ' (sem redução por anexo)') };
    }
    return null;
  }
  form.codigo.addEventListener('input', function () {
    var r = reducaoDoCodigo(form.codigo.value);
    $('#simCodigoInfo').textContent = r ? r.txt : (soDig(form.codigo.value).length >= 8 ? 'Código não encontrado.' : '');
    if (r) form.red.value = String(r.red);
    simular();
  });
  form.addEventListener('input', function (ev) { if (ev.target !== form.codigo) simular(); });
  form.addEventListener('submit', function (ev) { ev.preventDefault(); });

  function simular() {
    var v = numBR(form.valor.value), red = +form.red.value, nc = form.regime.value === 'nc';
    var ref = numBR(form.refcbs.value) || REF_CBS;
    var pis = v * (nc ? 1.65 : 0.65) / 100, cof = v * (nc ? 7.6 : 3) / 100;
    var f = 1 - red / 100;
    var cbs26 = v * 0.9 * f / 100, ibs26 = v * 0.1 * f / 100;
    var aCbs = (ref - 0.1) * f, aIbs = 0.1 * f;
    var cbs27 = v * aCbs / 100, ibs27 = v * aIbs / 100;
    var t26 = pis + cof, t27 = cbs27 + ibs27, dif = t27 - t26;
    $('#resSim').innerHTML =
      '<div class="comp">' +
      '<div class="ano"><h4>2026</h4><dl>' +
      '<dt>PIS (' + pct(nc ? 1.65 : 0.65) + ')</dt><dd>' + brl(pis) + '</dd>' +
      '<dt>Cofins (' + pct(nc ? 7.6 : 3) + ')</dt><dd>' + brl(cof) + '</dd>' +
      '<dt>CBS de teste (' + pct(0.9 * f) + ')</dt><dd class="riscado" title="Ano de teste">' + brl(cbs26) + '</dd>' +
      '<dt>IBS de teste (' + pct(0.1 * f) + ')</dt><dd class="riscado" title="Ano de teste">' + brl(ibs26) + '</dd>' +
      '<dt class="total">Total considerado</dt><dd class="total">' + brl(t26) + '</dd></dl></div>' +
      '<div class="ano"><h4>2027</h4><dl>' +
      '<dt>PIS e Cofins</dt><dd>extintos</dd>' +
      '<dt>CBS (' + pct(aCbs) + ')</dt><dd>' + brl(cbs27) + '</dd>' +
      '<dt>IBS (' + pct(aIbs) + ')</dt><dd>' + brl(ibs27) + '</dd>' +
      '<dt>Redução aplicada</dt><dd>' + (red === 100 ? 'alíquota zero' : red ? red + '%' : 'nenhuma') + '</dd>' +
      '<dt class="total">Total</dt><dd class="total">' + brl(t27) + '</dd></dl></div>' +
      '</div>' +
      '<div class="resumo">' +
      '<div class="num destaque"><span>Diferença 2027 − 2026</span><b>' + (dif >= 0 ? '+' : '−') + brl(Math.abs(dif)) + '</b><small>' + (t26 ? (dif >= 0 ? 'aumento de ' : 'redução de ') + pct(Math.abs(dif) / t26 * 100, 1) : '') + ' sobre o total de 2026</small></div>' +
      '<div class="num"><span>Carga 2026 (PIS+Cofins)</span><b>' + pct(v ? t26 / v * 100 : 0) + '</b><small>do valor da operação</small></div>' +
      '<div class="num"><span>Carga 2027 (CBS+IBS)</span><b>' + pct(v ? t27 / v * 100 : 0) + '</b><small>do valor da operação</small></div>' +
      '</div>' +
      '<div class="nota info">Em 2026, a CBS (0,9%) e o IBS (0,1%) de teste aparecem riscados e não entram no total: o recolhimento é dispensado para quem cumprir as obrigações acessórias e, se houver recolhimento, ele é compensado com PIS e Cofins (art. 348 da LC 214/2025). Essas alíquotas de teste não se aplicam ao Simples Nacional. Em 2027, a CBS é a alíquota de referência menos 0,1 ponto percentual (art. 347) e o IBS é de 0,05% estadual + 0,05% municipal (art. 344), ambos com a redução do produto ou serviço. A simulação não considera créditos, ICMS, ISS, IPI nem a diferença de base de cálculo entre os tributos.</div>';
  }

  /* ---------------- benefícios: todas as possibilidades ---------------- */
  var filtroBenef = 'todos';
  function ehNbs(raw) { return raw.length && /^1\./.test(raw[0]); }
  function linkCodigo(raw, nbs) {
    var d = soDig(raw);
    var href = nbs ? (d.length === 9 ? '#nbs/' + d : '#nbs?q=' + encodeURIComponent(raw)) : (d.length === 8 ? '#ncm/' + d : '#ncm?q=' + encodeURIComponent(raw));
    var rot = /^\d{2}$/.test(raw) ? 'Cap. ' + raw : raw;
    return '<a class="chip" href="' + href + '">' + esc(rot) + '</a>';
  }
  function montaBenef() {
    var q = norm($('#buscaBenef').q.value || '').trim();
    var ordem = Object.keys(ANX).sort(function (a, b) { return ANX[b].r - ANX[a].r; });
    var h = '', total = 0;
    ordem.forEach(function (k) {
      var a = ANX[k], cl = classe(a.c);
      var itens = [];
      REG.forEach(function (r, idx) { if (r[0] === k) itens.push(r); });
      var nbs = itens.length && itens.every(function (r) { return ehNbs(r[3]); });
      var misto = !nbs && itens.some(function (r) { return ehNbs(r[3]); });
      if (filtroBenef === 'zero' && a.r !== 100) return;
      if (filtroBenef === 'reduz' && a.r === 100) return;
      if (filtroBenef === 'is') return;
      var cab = norm(nomeAnexo(k) + ' ' + a.t + ' ' + a.c);
      var vis = itens.filter(function (r) {
        var tNbs = ehNbs(r[3]);
        if (filtroBenef === 'ncm' && tNbs) return false;
        if (filtroBenef === 'nbs' && !tNbs) return false;
        return !q || cab.indexOf(q) >= 0 || norm(r[1] + ' ' + r[2] + ' ' + r[3].join(' ') + ' ' + soDig(r[3].join(' '))).indexOf(q) >= 0;
      });
      if (!vis.length) return;
      total += vis.length;
      var qtdCod = vis.reduce(function (s, r) { return s + r[5]; }, 0);
      h += '<details class="anexo"' + (q || filtroBenef !== 'todos' ? ' open' : '') + '><summary>' +
        '<div class="anx-tit"><span class="anx-num">' + esc(nomeAnexo(k).replace('LC 214/2025, ', '')) + '</span><b>' + esc(a.t) + '</b></div>' +
        '<div class="anx-meta">' + (/^Art\. 133/.test(k) ? '<span class="tag cond">Condicionada · −60%</span>' : tagReducao(a.r)) +
        '<span>CST <strong>' + esc(cl.cst) + '</strong></span><span>cClassTrib <strong>' + esc(a.c) + '</strong></span>' +
        '<span>' + vis.length + ' ' + (vis.length > 1 ? 'itens' : 'item') + ' · ' + qtdCod.toLocaleString('pt-BR') + ' ' + (nbs ? 'NBS' : misto ? 'códigos' : 'NCM') + '</span></div>' +
        '<svg class="ic seta" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg></summary><div class="anx-itens">' +
        (a.v && a.v.length ? '<p class="var">Variante: cClassTrib <b>' + esc(a.v[0]) + '</b> — ' + esc(a.v[1]) + '.</p>' : '') +
        vis.map(function (r) {
          var tNbs = ehNbs(r[3]);
          return '<div class="anx-item"><span class="anx-it">' + (/^Art/.test(k) ? '' : 'Item ') + esc(r[1]) + '</span><div><p>' + esc(r[2]) + '</p>' +
            '<div class="chips">' + r[3].map(function (c) { return linkCodigo(c, tNbs); }).join('') + '</div>' +
            (r[4].length ? '<div class="chips exc"><span>Exceto:</span>' + r[4].map(function (c) { return '<span class="chip off">' + esc(c) + '</span>'; }).join('') + '</div>' : '') +
            '</div><span class="anx-qtd">' + r[5].toLocaleString('pt-BR') + '<small>' + (tNbs ? 'NBS' : 'NCM') + '</small></span></div>';
        }).join('') + '</div></details>';
    });
    if (filtroBenef === 'todos' || filtroBenef === 'is' || filtroBenef === 'ncm') {
      var isVis = RG.is.filter(function (s) { return !q || norm('imposto seletivo ' + s[0] + ' ' + s[1] + ' ' + s[2].join(' ') + ' ' + soDig(s[2].join(' '))).indexOf(q) >= 0; });
      if (isVis.length) {
        total += isVis.length;
        h += '<details class="anexo is"' + (q || filtroBenef !== 'todos' ? ' open' : '') + '><summary>' +
          '<div class="anx-tit"><span class="anx-num">Anexo XVII</span><b>Bens sujeitos ao Imposto Seletivo</b></div>' +
          '<div class="anx-meta"><span class="tag is">Imposto Seletivo</span><span>A partir de 2027</span><span>' + isVis.length + ' grupos · ' + isVis.reduce(function (s, x) { return s + x[4]; }, 0) + ' NCM</span></div>' +
          '<svg class="ic seta" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg></summary><div class="anx-itens">' +
          '<p class="var">' + esc(RG.is_ressalva) + '</p>' +
          isVis.map(function (s) {
            return '<div class="anx-item"><span class="anx-it">IS</span><div><p>' + esc(s[0]) + (s[1] ? ' — ' + esc(s[1]) : '') + '</p>' +
              '<div class="chips">' + s[2].map(function (c) { return linkCodigo(c, false); }).join('') + '</div>' +
              (s[3].length ? '<div class="chips exc"><span>Exceto:</span>' + s[3].map(function (c) { return '<span class="chip off">' + esc(c) + '</span>'; }).join('') + '</div>' : '') +
              '</div><span class="anx-qtd">' + s[4] + '<small>NCM</small></span></div>';
          }).join('') + '</div></details>';
      }
    }
    $('#resBenef').innerHTML = (total ? '<div class="lista-cab"><span><b>' + total + '</b> ' + (total > 1 ? 'itens' : 'item') + ' de benefício' + (q ? ' para <b>' + esc($('#buscaBenef').q.value) + '</b>' : '') + '</span><span>toque no anexo para abrir</span></div>' : '') +
      (h || '<div class="vazio">Nenhum item encontrado com esse filtro.</div>');
  }
  $('#buscaBenef').addEventListener('submit', function (ev) { ev.preventDefault(); });
  $('#buscaBenef').q.addEventListener('input', montaBenef);
  $('#filtrosBenef').addEventListener('click', function (ev) {
    var b = ev.target.closest('button'); if (!b) return;
    filtroBenef = b.dataset.f;
    $$('#filtrosBenef button').forEach(function (x) { x.classList.toggle('ativo', x === b); });
    montaBenef();
  });
  $('#resBenef').addEventListener('click', function (ev) {
    var a = ev.target.closest('a.chip'); if (!a) return;
    ev.preventDefault(); history.pushState(null, '', a.getAttribute('href')); rota(); window.scrollTo(0, 0);
  });

  /* ---------------- simulador de preço de venda ---------------- */
  var fp = $('#formPreco');
  function linhaDl(rot, val, cls) { return '<dt' + (cls ? ' class="' + cls + '"' : '') + '>' + rot + '</dt><dd' + (cls ? ' class="' + cls + '"' : '') + '>' + val + '</dd>'; }
  function calculaPreco() {
    var servico = fp.tipo.value === 'servico';
    var custo = numBR(fp.custo.value), m = numBR(fp.margem.value) / 100, d = numBR(fp.desp.value) / 100, ic = numBR(fp.icms.value) / 100;
    var red = +fp.red.value, f = 1 - red / 100, nc = fp.regime.value === 'nc';
    var ref = numBR(fp.refcbs.value) || REF_CBS;
    var aPis = nc ? 0.0165 : 0.0065, aCof = nc ? 0.076 : 0.03;
    var nomeImp = servico ? 'ISS' : 'ICMS';
    var div26 = 1 - (ic + aPis + aCof + m + d), div27 = 1 - (ic + m + d);
    if (custo <= 0) { $('#resPreco').innerHTML = '<div class="vazio">Informe o custo unitário para calcular.</div>'; return; }
    if (div26 <= 0 || div27 <= 0) { $('#resPreco').innerHTML = '<div class="vazio">A soma de margem, despesas e impostos chegou a 100% ou mais do preço. Reduza algum dos percentuais.</div>'; return; }

    // 2026: tributos por dentro do preço; CBS/IBS de teste destacados (compensáveis/dispensados — art. 348)
    var p26 = custo / div26;
    var icms26 = p26 * ic, pis26 = p26 * aPis, cof26 = p26 * aCof, desp26 = p26 * d, luc26 = p26 * m;
    var base26 = p26 - icms26 - pis26 - cof26;
    var cbsT = base26 * 0.009 * f, ibsT = base26 * 0.001 * f;

    // 2027: sem PIS/Cofins; CBS/IBS por fora, base sem ICMS/ISS (art. 12, §2º, V)
    var p27 = custo / div27;
    var icms27 = p27 * ic, desp27 = p27 * d, luc27 = p27 * m;
    var base27 = p27 - icms27;
    var aCbs = (ref - 0.1) * f / 100, aIbs = 0.001 * f;
    var cbs27 = base27 * aCbs, ibs27 = base27 * aIbs;
    var tot27 = p27 + cbs27 + ibs27;
    var varCli = (tot27 - p26) / p26 * 100;

    $('#resPreco').innerHTML =
      '<div class="resumo resumo-3">' +
      '<div class="num"><span>Preço em 2026</span><b>' + brl(p26) + '</b><small>valor da nota, tributos por dentro</small></div>' +
      '<div class="num destaque"><span>Preço em 2027</span><b>' + brl(p27) + '</b><small>+ CBS e IBS destacados = ' + brl(tot27) + ' ao cliente</small></div>' +
      '<div class="num"><span>Cliente paga</span><b>' + (varCli >= 0 ? '+' : '−') + pct(Math.abs(varCli), 1) + '</b><small>' + (varCli >= 0 ? 'a mais' : 'a menos') + ' em 2027, com a mesma margem</small></div>' +
      '</div>' +
      '<div class="comp">' +
      '<div class="ano"><h4>2026</h4><dl>' +
      linhaDl('Custo', brl(custo)) +
      linhaDl(nomeImp + ' (' + pct(ic * 100) + ')', brl(icms26)) +
      linhaDl('PIS (' + pct(aPis * 100) + ')', brl(pis26)) +
      linhaDl('Cofins (' + pct(aCof * 100) + ')', brl(cof26)) +
      linhaDl('Despesas (' + pct(d * 100) + ')', brl(desp26)) +
      linhaDl('Lucro (' + pct(m * 100) + ')', brl(luc26)) +
      linhaDl('Preço de venda', brl(p26), 'total') +
      linhaDl('CBS teste (' + pct(0.9 * f) + ')', '<span class="riscado">' + brl(cbsT) + '</span>') +
      linhaDl('IBS teste (' + pct(0.1 * f) + ')', '<span class="riscado">' + brl(ibsT) + '</span>') +
      '</dl></div>' +
      '<div class="ano"><h4>2027</h4><dl>' +
      linhaDl('Custo', brl(custo)) +
      linhaDl(nomeImp + ' (' + pct(ic * 100) + ')', brl(icms27)) +
      linhaDl('PIS e Cofins', 'extintos') +
      linhaDl('Despesas (' + pct(d * 100) + ')', brl(desp27)) +
      linhaDl('Lucro (' + pct(m * 100) + ')', brl(luc27)) +
      linhaDl('Preço de venda', brl(p27), 'total') +
      linhaDl('CBS (' + pct(aCbs * 100) + ')', '+ ' + brl(cbs27)) +
      linhaDl('IBS (' + pct(aIbs * 100) + ')', '+ ' + brl(ibs27)) +
      linhaDl('Total ao cliente', brl(tot27), 'total') +
      '</dl></div>' +
      '</div>' +
      '<div class="nota info"><b>Como o cálculo é feito.</b> Em 2026, o preço é obtido pelo divisor <code>custo ÷ (1 − ' + nomeImp + ' − PIS − Cofins − despesas − margem)</code>. A CBS e o IBS de teste aparecem riscados porque são dispensados para quem cumpre as obrigações acessórias ou compensados com PIS e Cofins (art. 348). Em 2027, o preço é <code>custo ÷ (1 − ' + nomeImp + ' − despesas − margem)</code>, e a CBS e o IBS entram por fora, sobre o preço sem o ' + nomeImp + ' (art. 12, § 2º, da LC 214/2025)' + (red ? ', com redução de ' + red + '%' : '') + '. A simulação não considera créditos de CBS e IBS do cliente, substituição tributária, IPI nem benefícios de ICMS.</div>';
  }
  fp.addEventListener('submit', function (ev) { ev.preventDefault(); });
  fp.addEventListener('input', function (ev) {
    if (ev.target === fp.codigo) {
      var r = reducaoDoCodigo(fp.codigo.value);
      $('#precoCodigoInfo').textContent = r ? r.txt : (soDig(fp.codigo.value).length >= 8 ? 'Código não encontrado.' : '');
      if (r) fp.red.value = String(r.red);
    }
    calculaPreco();
  });
  fp.addEventListener('change', function (ev) {
    if (ev.target.name === 'tipo') {
      var serv = fp.tipo.value === 'servico';
      $('#rotIcms').textContent = serv ? 'Alíquota de ISS (%)' : 'Alíquota de ICMS (%)';
      if (serv && fp.icms.value === '19') fp.icms.value = '5';
      if (!serv && fp.icms.value === '5') fp.icms.value = '19';
      fp.codigo.placeholder = serv ? 'Ex.: 1.2301.23.00' : 'Ex.: 1905.90.10';
    }
    calculaPreco();
  });

  /* ---------------- início ---------------- */
  $('#metaNcm').textContent = RG.meta.ncm_ato + ', ' + RG.meta.ncm_vig.toLowerCase();
  $('#ano').textContent = new Date().getFullYear();
  rota();
})();
