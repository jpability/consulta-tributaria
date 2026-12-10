# Consulta NCM / NBS na Reforma Tributária — Ability

Site estático (HTML, CSS e JavaScript), sem servidor nem banco de dados. Funciona em qualquer hospedagem.

## Estrutura

| Pasta/arquivo | O que é |
|---|---|
| `index.html` | Página única: Produtos (NCM), Serviços (NBS), Simular (2026 × 2027) e Tabela (CST/cClassTrib) |
| `css/estilo.css` | Visual da Ability (temas claro e escuro, mesma paleta do Portal de Automações) |
| `js/app.js` | Busca, detalhes, simulador, tema e rotas (`#ncm/10063021`, `#nbs/123012300`) |
| `dados/*.js` | Bases geradas a partir das fontes oficiais (não editar à mão) |
| `img/logo.png` | Logo da Ability |
| `ferramentas/` | Scripts para regerar os dados (não precisa subir para a hospedagem) |

## Publicar no domínio da empresa

**Subpasta (`suaempresa.com.br/consulta`)**: envie para a pasta `consulta` da hospedagem (painel ou FTP) **somente** `index.html`, `css/`, `js/`, `dados/` e `img/`.

**Subdomínio (`consulta.suaempresa.com.br`)**: publique as mesmas pastas num serviço gratuito de site estático (Cloudflare Pages, Vercel ou GitHub Pages) e crie, no DNS do domínio, um registro `CNAME` com o nome `consulta` apontando para o endereço que o serviço informar.

## Fontes oficiais (dados de 10/12/2026)

- Tabela NCM: Portal Único Siscomex (Resolução Gecex nº 926/2026).
- Lista NBS e classificações tributárias: Calculadora de Tributos da Receita Federal, dados abertos (versão 1.7.3, base V0074).
- Tabela CST/cClassTrib: IT 2025.002 v1.71 (Portal da Conformidade Fácil / SVRS).
- Anexos I a XV e XVII e arts. 133, 147, 343 a 348: LC 214/2025, texto compilado do Planalto, com as alterações da LC 227/2026 (o Anexo XIV foi revogado).
- Alíquota de referência da CBS de 2027 (11,3%): Calculadora oficial (dados abertos). Ela pode ser ajustada no simulador.

## Atualizar os dados

1. Baixe de novo a tabela NCM do Siscomex para `ferramentas/oficial/ncm_siscomex.json` e a nova planilha cClassTrib para `ferramentas/oficial/cclasstrib.xlsx`.
2. Se a LC 214 mudar algum anexo, ajuste `ferramentas/regras.py`, onde cada item do anexo tem seus códigos, exceções e ressalvas.
3. Rode o comando abaixo e suba a pasta `dados/` de novo.

```powershell
python -I ferramentas\build.py ferramentas .
```

## Limites conhecidos

- O enquadramento é feito pelo código: itens com condições (destinação, registro na Anvisa, "em conformidade com a legislação específica" etc.) aparecem como possíveis, e a classificação final fica a cargo da empresa.
- Reduções por atividade ou prestador (profissões intelectuais, hotelaria, bares e restaurantes etc.) aparecem como lista de referência na consulta de NBS, sem vínculo automático com o código.
- As alíquotas de 2029 em diante ainda dependem de resolução do Senado. O site mostra "a fixar" em vez de estimar.
