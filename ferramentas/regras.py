# Regras extraídas do texto compilado da LC 214/2025 (Planalto, consulta em 10/12/2026),
# já sem os trechos revogados. Códigos como aparecem na lei; a normalização (só dígitos) é feita no build.
# Formato: (anexo, item, descrição, [códigos incluídos], [códigos excluídos], [anexos ressalvados])

ANEXOS = {
    'I':    {'titulo': 'Produtos destinados à alimentação humana (cesta básica nacional)', 'cclass': '200003', 'red': 100, 'tipo': 'NCM'},
    'II':   {'titulo': 'Serviços de educação', 'cclass': '200028', 'red': 60, 'tipo': 'NBS'},
    'III':  {'titulo': 'Serviços de saúde', 'cclass': '200029', 'red': 60, 'tipo': 'NBS'},
    'IV':   {'titulo': 'Dispositivos médicos', 'cclass': '200030', 'red': 60, 'tipo': 'NCM', 'variante': ('200005', 'Alíquota zero quando adquiridos pela administração pública e entidades de saúde imunes')},
    'V':    {'titulo': 'Dispositivos de acessibilidade para pessoas com deficiência', 'cclass': '200031', 'red': 60, 'tipo': 'NCM', 'variante': ('200008', 'Alíquota zero quando adquiridos pela administração pública e entidades imunes')},
    'VI':   {'titulo': 'Composições para nutrição enteral/parenteral e fórmulas para erros inatos do metabolismo', 'cclass': '200033', 'red': 60, 'tipo': 'NCM', 'variante': ('200011', 'Alíquota zero quando adquiridas pela administração pública e entidades imunes')},
    'VII':  {'titulo': 'Alimentos destinados ao consumo humano', 'cclass': '200034', 'red': 60, 'tipo': 'NCM'},
    'VIII': {'titulo': 'Produtos de higiene pessoal e limpeza', 'cclass': '200035', 'red': 60, 'tipo': 'NCM'},
    'IX':   {'titulo': 'Insumos agropecuários e aquícolas', 'cclass': '200038', 'red': 60, 'tipo': 'NCM/NBS', 'variante': ('515001', 'Diferimento com redução de 60%, nas operações sujeitas a diferimento')},
    'X':    {'titulo': 'Produções nacionais artísticas, culturais, de eventos, jornalísticas e audiovisuais', 'cclass': '200039', 'red': 60, 'tipo': 'NCM/NBS'},
    'XI':   {'titulo': 'Soberania e segurança nacional, segurança da informação e cibernética', 'cclass': '200043', 'red': 60, 'tipo': 'NCM/NBS', 'variante': ('200044', 'Operações de segurança da informação e cibernética por sociedades com sócio brasileiro (art. 138, §4º)')},
    'XII':  {'titulo': 'Dispositivos médicos — alíquota zero', 'cclass': '200004', 'red': 100, 'tipo': 'NCM'},
    'XIII': {'titulo': 'Dispositivos de acessibilidade — alíquota zero', 'cclass': '200007', 'red': 100, 'tipo': 'NCM'},
    'XV':   {'titulo': 'Produtos hortícolas, frutas e ovos', 'cclass': '200014', 'red': 100, 'tipo': 'NCM'},
    # Hipóteses previstas em artigos (sem anexo próprio), com NCM citado ou definido pela natureza do produto
    'Art. 147': {'titulo': 'Produtos de cuidados básicos à saúde menstrual', 'cclass': '200013', 'red': 100, 'tipo': 'NCM'},
    'Art. 133': {'titulo': 'Medicamentos registrados na Anvisa ou produzidos por farmácias de manipulação', 'cclass': '200032', 'red': 60, 'tipo': 'NCM', 'variante': ('200009', 'Alíquota zero para os medicamentos de que trata o art. 146 (consulte a lista vigente)')},
}

R = []
def r(anexo, item, desc, inc, exc=(), ress=()):
    R.append((anexo, item, desc, list(inc), list(exc), list(ress)))

# ---------------- ANEXO I ----------------
r('I', '1', 'Arroz das subposições 1006.20 e 1006.30 e do código 1006.40.00 da NCM/SH', ['1006.20', '1006.30', '1006.40.00'])
r('I', '2', 'Leite, em conformidade com os requisitos da legislação específica relativos ao consumo direto pela população', ['0401.10.10', '0401.10.90', '0401.20.10', '0401.20.90', '0401.40.10', '0401.50.10'])
r('I', '3', 'Leite em pó, em conformidade com os requisitos da legislação específica', ['0402.10.10', '0402.10.90', '0402.21.10', '0402.21.20', '0402.29.10', '0402.29.20'])
r('I', '4', 'Fórmulas infantis, em conformidade com os requisitos da legislação específica', ['1901.10.10', '1901.10.90', '2106.90.90'])
r('I', '5', 'Manteiga', ['0405.10.00'])
r('I', '6', 'Margarina', ['1517.10.00'])
r('I', '7', 'Feijões', ['0713.33.19', '0713.33.29', '0713.33.99', '0713.35.90'])
r('I', '8', 'Café da posição 09.01 e da subposição 2101.1', ['09.01', '2101.1'])
r('I', '9', 'Óleo de babaçu, em conformidade com os requisitos da legislação específica relativos ao consumo como alimento', ['1513.21.20'])
r('I', '10', 'Farinha de mandioca e tapioca e seus sucedâneos', ['1106.20.00', '1903.00.00'])
r('I', '11', 'Farinha, grumos e sêmolas, de milho', ['1102.20.00', '1103.13.00'])
r('I', '12', 'Grãos de milho', ['1104.19.00', '1104.23.00'])
r('I', '13', 'Farinha de trigo', ['1101.00.10'])
r('I', '14', 'Açúcar', ['1701.14.00', '1701.99.00'])
r('I', '15', 'Massas alimentícias da subposição 1902.1', ['1902.1'])
r('I', '16', 'Pão comumente denominado pão francês (1905.90.90) e a pré-mistura ou massa para sua preparação (1901.20.10 e 1901.20.90)', ['1905.90.90', '1901.20.10', '1901.20.90'])
r('I', '17', 'Grãos de aveia', ['1104.12.00', '1104.22.00'])
r('I', '18', 'Farinha de aveia', ['1102.90.00'])
r('I', '19', 'Carnes bovina, suína, ovina, caprina e de aves e produtos de origem animal (exceto foies gras)',
  ['02.01', '02.02', '0206.10.00', '0206.2', '0210.20.00', '02.03', '0206.30.00', '0206.4', '0209.10', '0210.1',
   '02.04', '0210.99.20', '0210.99.90', '0206.80.00', '0206.90.00', '02.07', '0209.90.00', '0210.99.1'],
  ['0207.43.00', '0207.53.00'])
r('I', '20', 'Peixes e carnes de peixes (exceto salmonídeos, atuns, bacalhaus, hadoque, saithe e ovas e outros subprodutos)',
  ['03.02', '03.03', '03.04'],
  ['0302.1', '0302.3', '0302.51.00', '0302.52.00', '0302.53.00', '0302.9',
   '0303.1', '0303.4', '0303.63.00', '0303.64.00', '0303.65.00', '0303.9',
   '0304.4', '0304.5', '0304.7', '0304.8', '0304.9'])
r('I', '21', 'Queijos tipo mozarela, minas, prato, coalho, ricota, requeijão, provolone, parmesão, queijo fresco não maturado e queijo do reino', ['0406.10.10', '0406.10.90', '0406.20.00', '0406.90.10', '0406.90.20', '0406.90.30'])
r('I', '22', 'Sal em conformidade com os requisitos da legislação específica relativos ao teor de iodo', ['2501.00.20', '2501.00.90'])
r('I', '23', 'Mate da posição 09.03', ['09.03'])
r('I', '24', 'Farinha com baixo teor de proteína para pessoas com aminoacidopatias, acidemias e defeitos do ciclo da ureia', ['1901.90.90'])
r('I', '25', 'Massas com baixo teor de proteína para pessoas com aminoacidopatias, acidemias e defeitos do ciclo da ureia', ['1902.19.00'])
r('I', '26', 'Fórmulas dietoterápicas para erros inatos do metabolismo', ['2106.90.90'])

# ---------------- ANEXO II (NBS) ----------------
r('II', '1', 'Ensino Infantil, inclusive creche e pré-escola', ['1.2201.1'])
r('II', '2', 'Ensino Fundamental', ['1.2201.20.00'])
r('II', '3', 'Ensino Médio', ['1.2201.30.00'])
r('II', '4', 'Ensino Técnico de Nível Médio', ['1.2202.00.00'])
r('II', '5', 'Ensino para jovens e adultos (EJA)', ['1.2203'])
r('II', '6', 'Ensino Superior (graduação, pós-graduação, extensão e cursos sequenciais)', ['1.2204'])
r('II', '7', 'Ensino de sistemas linguísticos de natureza visomotora e de escrita tátil', ['1.2205.13.00'])
r('II', '8', 'Ensino de línguas nativas de povos originários', ['1.2205.13.00'])

# ---------------- ANEXO III (NBS) ----------------
for it, d, c in [
    ('1', 'Serviços cirúrgicos', '1.2301.11.00'), ('2', 'Serviços ginecológicos e obstétricos', '1.2301.12.00'),
    ('3', 'Serviços psiquiátricos', '1.2301.13.00'), ('4', 'Serviços prestados em Unidades de Terapia Intensiva', '1.2301.14.00'),
    ('5', 'Serviços de atendimento de urgência', '1.2301.15.00'), ('6', 'Serviços hospitalares não classificados em subposições anteriores', '1.2301.19.00'),
    ('7', 'Serviços de clínica médica', '1.2301.21.00'), ('8', 'Serviços médicos especializados', '1.2301.22.00'),
    ('9', 'Serviços odontológicos', '1.2301.23.00'), ('10', 'Serviços de enfermagem', '1.2301.91.00'),
    ('11', 'Serviços de fisioterapia', '1.2301.92.00'), ('12', 'Serviços laboratoriais', '1.2301.93.00'),
    ('13', 'Serviços de diagnóstico por imagem', '1.2301.94.00'), ('14', 'Serviços de bancos de material biológico humano', '1.2301.95.00'),
    ('15', 'Serviços de ambulância', '1.2301.96.00'), ('16', 'Serviços de assistência ao parto e pós-parto', '1.2301.97.00'),
    ('17', 'Serviços de psicologia', '1.2301.98.00'),
    ('18-26, 28', 'Vigilância sanitária, epidemiologia, vacinação, fonoaudiologia, nutrição, optometria, instrumentação cirúrgica, biomedicina, serviços farmacêuticos e serviços domiciliares de apoio', '1.2301.99.00'),
    ('27', 'Serviços de cuidado e assistência a idosos e pessoas com deficiência em unidades de acolhimento', '1.2302'),
    ('29', 'Serviços de esterilização', '1.2301.99.0'),
    ('30', 'Serviços funerários, de cremação e de embalsamamento', '1.2603.00.00'),
]:
    r('III', it, d, [c])

# ---------------- ANEXO IV ----------------
for it, d, cs in [
    ('1', 'Bolsa para drenagem', ['3926.90.30']),
    ('2', 'Sistema para drenagem com conjunto intermediário para medição contínua da diurese', ['9018.90.99']),
    ('3', 'Chapas e filmes para raios-X, sensibilizados em uma face', ['3701.10.10']),
    ('4', 'Cimentos para reconstituição óssea', ['3006.40.20']),
    ('5', 'Substitutos de enxerto ósseo', ['3004.90.99']),
    ('6', 'Coletor para unidade de drenagem externa', ['3926.90.40']),
    ('7', 'Conector completo com tampa', ['3917.40']),
    ('8', 'Conector em Y', ['3917.40']),
    ('9', 'Conjuntos de troca e concentrados polieletrolíticos para diálise', ['3004.90.99']),
    ('10', 'Conjunto para autotransfusão', ['9018.90.10']),
    ('11', 'Conjunto para hidrocefalia de baixo perfil', ['9021.90.19']),
    ('12', 'Conjunto para hidrocefalia standard', ['9021.90.19', '9021.90.80']),
    ('13', 'Eletrodo endocárdico definitivo', ['9021.90.91']),
    ('14', 'Eletrodo epicárdico definitivo', ['9021.90.91']),
    ('15', 'Eletrodo para marcapasso temporário endocárdico', ['9021.90.91']),
    ('16', 'Eletrodo para marcapasso temporário epicárdico', ['9021.90.91']),
    ('17', 'Espaçador de tendão', ['9021.90.19']),
    ('18', 'Filmes especiais para raios-X sensibilizados em ambas as faces', ['3702.10.20']),
    ('19', 'Filmes especiais para raios-X sensibilizados em uma face', ['3702.10.10']),
    ('20', 'Filtro de linha arterial e venoso', ['8421.29.90']),
    ('21', 'Filtro de sangue arterial e venoso para recirculação', ['8421.29.90']),
    ('22', 'Filtro para cardioplegia', ['8421.29.90']),
    ('23', 'Categutes e materiais esterilizados para suturas cirúrgicas, adesivos esterilizados, laminárias, hemostáticos absorvíveis e barreiras antiaderentes esterilizadas', ['3006.10']),
    ('24', 'Hemoconcentrador para circulação extracorpórea', ['9018.90.40']),
    ('25', 'Hemodialisador capilar', ['8421.29.11']),
    ('26', 'Marcapasso cardíaco câmara dupla', ['9021.50.00']),
    ('27', 'Marcapasso cardíaco multiprogramável com telemetria', ['9021.50.00']),
    ('28', 'Outras chapas e filmes para raios-X', ['3701.10.29']),
    ('29', 'Oxigenador de bolha com tubos para circulação extracorpórea', ['9018.90.99']),
    ('30', 'Oxigenador de membrana com tubos para circulação extracorpórea', ['9018.90.99']),
    ('31', 'Reservatório de cardiotomia', ['9018.90.99']),
    ('32', 'Reservatório para cardioplegia com tubo sem filtro', ['9018.90.99']),
    ('33', 'Rins artificiais', ['9018.90.40']),
    ('34', 'Shunt lombo-peritonal', ['9021.90.19']),
    ('35', 'Substituto temporário de pele (biológica/sintética)', ['3005.90.90']),
    ('36', 'Tela inorgânica', ['3006.10.90']),
    ('37', 'Válvula para hidrocefalia', ['9021.90.19', '9021.90.89']),
    ('38', 'Válvula para tratamento de ascite', ['9021.90.19']),
    ('39', 'Fonte de irídio 192', ['2844.43.90']),
    ('40', 'Stent vascular', ['9021.90.12']),
    ('41', 'Reprocessador de filtros utilizados em hemodiálise', ['8479.89.99']),
    ('42', 'Implantes osseointegráveis e seus componentes, destinados a sustentar, acoplar ou fixar próteses dentárias', ['9021.29.00', '9021.10.10', '9021.10.20']),
    ('43', 'Cardiodesfibrilador implantável', ['9021.90.11']),
    ('44', 'Espiral para embolização', ['9021.90.12']),
    ('45', 'Imunoglobulina anti-Rh', ['3002.12.21']),
    ('46', 'Outras imunoglobulinas séricas', ['3002.12.22']),
    ('47', 'Concentrado de fator VIII', ['3002.12.23']),
    ('48', 'Outras frações do sangue (exceto as preparadas como medicamentos e outras ressalvas do item)', ['3002.12.21', '3002.12.29']),
    ('49', 'Reagentes de diagnóstico ou de laboratório e materiais de referência certificados (exceto os da posição 30.06)', ['3822.1']),
    ('50', 'Reagentes de diagnóstico concebidos para serem administrados ao paciente, à base de somatoliberina', ['3006.30.21']),
    ('51', 'Produtos para obturação dentária, exceto cimentos', ['3006.40.12']),
    ('52', 'Preparações em gel para uso em medicina humana ou veterinária como lubrificante ou agente de ligação', ['3006.70.00']),
    ('53', 'Bolsas para uso em colostomia, ileostomia e urostomia', ['3006.91.10']),
    ('54', 'Equipamentos identificáveis para ostomia, exceto bolsas', ['3006.91.90']),
    ('55', 'Bolsas para uso em medicina (hemodiálise e usos semelhantes)', ['3926.90.30']),
    ('56', 'Artigos exclusivamente de laboratório de análises clínicas', ['3926.90.40']),
    ('57', 'Acessórios de plástico utilizados em linhas de sangue para hemodiálise', ['3926.90.50']),
    ('58', 'Luvas cirúrgicas e luvas de procedimento', ['4015.1']),
    ('59', 'Seringas, mesmo com agulhas', ['9018.31']),
    ('60', 'Agulhas tubulares de metal e agulhas para suturas', ['9018.32']),
    ('61', 'Agulhas, exceto as de metal e as para suturas', ['9018.39.10']),
    ('62', 'Sondas, cateteres e cânulas, individualmente ou em conjunto', ['9018.39.2']),
    ('63', 'Lancetas para vacinação e cautérios', ['9018.39.30']),
    ('64', 'Instrumentos semelhantes a seringas, agulhas, cateteres e cânulas', ['9018.39.9']),
    ('65', 'Brocas para odontologia', ['9018.49.1']),
    ('66', 'Limas', ['9018.49.20']),
    ('67', 'Grampos e clipes, seus aplicadores e extratores', ['9018.90.95']),
    ('68', 'Outros instrumentos e aparelhos para medicina, cirurgia e odontologia', ['9018.39.99', '9018.90.99']),
    ('69', 'Mesas de operação e para exames, camas hospitalares e de uso clínico', ['9402.90']),
    ('70', 'Fotocoagulador a laser', ['9018.20.10']),
    ('71', 'Bisturi elétrico', ['9018.90.21']),
    ('72', 'Aparelho de anestesia com monitor multiparâmetros', ['9018.90.99']),
    ('73', 'Autoclave', ['8419.81.10']),
    ('74', 'Retinógrafo', ['9018.50.90']),
    ('75', 'Meios de cultura', ['3821.00.00']),
    ('76', 'Termocicladores utilizados em diagnóstico e na pesquisa científica', ['8419.89.99']),
    ('77', 'Partes e peças de termocicladores', ['8419.90.40']),
    ('78', 'Pipetadores laboratoriais para diagnóstico e pesquisa científica', ['8479.89.12']),
    ('79', 'Cromatógrafo de fase líquida', ['9027.20.12']),
    ('80', 'Sequenciadores automáticos de ADN mediante eletroforese capilar', ['9027.20.21']),
    ('81', 'Aparelhos de eletroforese para diagnóstico e pesquisa científica', ['9027.20.29']),
    ('82', 'Analisadores por espectrofotometria para diagnóstico e pesquisa científica', ['9027.30']),
    ('83', 'Analisadores por fotometria para diagnóstico e pesquisa científica', ['9027.50.20']),
    ('84', 'Citômetro de fluxo', ['9027.50.50']),
    ('85', 'Analisadores por radiações ópticas para diagnóstico e pesquisa científica', ['9027.50.90']),
    ('86', 'Outros analisadores para diagnóstico e pesquisa científica', ['9027.89.99']),
    ('87', 'Espectrômetro de massa', ['9027.81.00']),
    ('88', 'Outros analisadores para diagnóstico', ['9027.89.99']),
    ('89', 'Micrótomo', ['9027.90.10']),
    ('90', 'Partes e peças de equipamentos analisadores laboratoriais', ['9027.90.9']),
    ('91', 'Preservativo', ['4014.10.00']),
    ('92', 'Dispositivo intrauterino (DIU)', ['9018.90.99']),
    ('93', 'Substância para conservação de órgãos e tecidos', ['3824.99.89']),
    ('94', 'Introdutor de punção para implante de eletrodo endocárdico', ['9021.90.91']),
    ('95', 'Enxerto tubular de politetrafluoretileno - PTFE', ['9021.90.99']),
    ('96', 'Enxerto arterial e venoso tubular inorgânico', ['9021.90.99']),
    ('97', 'Botão para crânio', ['9021.90.99']),
    ('98', 'Guia metálico para introdução de cateter duplo lúmen', ['9018.39.29']),
    ('99', 'Dilatador para implante de cateter duplo lúmen', ['9018.39.29']),
    ('100', 'Guia de troca para angioplastia', ['9018.39.29']),
    ('101', 'Introdutor para cateter com e sem válvula', ['9018.39.29']),
    ('102', 'Kit cânula', ['9018.39.99', '9018.39.91']),
    ('103', 'Dreno para sucção', ['9018.39.29']),
    ('104', 'Sistema de drenagem mediastinal', ['9018.39.29']),
    ('105', 'Conjunto descartável de balão intra-aórtico', ['9018.90.99']),
]:
    r('IV', it, d, cs)

# ---------------- ANEXO V ----------------
for it, d, cs in [
    ('1.1', 'Comando de embreagem manual, suas partes e acessórios (veículos de pessoas com deficiência física)', ['8708.99.10']),
    ('1.2', 'Comando de freio manual, suas partes e acessórios', ['8708.99.10']),
    ('1.3', 'Comando de acelerador manual, suas partes e acessórios', ['8708.99.10']),
    ('1.4', 'Inversão do pedal do acelerador, suas partes e acessórios', ['8708.99.10']),
    ('1.5', 'Prolongamento de pedais, suas partes e acessórios', ['8708.99.10']),
    ('1.6', 'Empunhadura, suas partes e acessórios', ['8708.29.99']),
    ('1.7', 'Servo acionadores de volante, suas partes e acessórios', ['8708.99.10']),
    ('1.8', 'Deslocamento de comandos do painel, suas partes e acessórios', ['8708.29.99']),
    ('1.9', 'Plataforma giratória para deslocamento do assento de veículo', ['8708.29.99']),
    ('1.10', 'Trilho elétrico para deslocamento do assento dianteiro', ['8708.29.99']),
    ('1.11', 'Plataforma de elevação para cadeira de rodas', ['8428.90.90']),
    ('1.12', 'Rampa para cadeira de rodas, suas partes e acessórios', ['8708.29.99']),
    ('1.13', 'Guincho para transportar cadeira de rodas', ['8425.31.10']),
    ('2.1', 'Bengala inteiriça, dobrável ou telescópica, com ponteira de náilon', ['6602.00.00']),
    ('2.2', 'Relógio em braille, com sintetizador de voz e mostrador ampliado', ['9102.11.10', '9102.11.90', '9102.91.00']),
    ('2.3', 'Termômetro digital com sistema de voz', ['9025.19.90']),
    ('2.4', 'Calculadora digital com sistema de voz', ['8470.10.00', '8470.29.00']),
    ('2.5', 'Agenda eletrônica com teclado em braille', ['8543.70.99']),
    ('2.6', 'Reglete para escrita em braille', ['9017.20.00']),
    ('2.7', 'Display braille e teclado em braille para microcomputador', ['8471.60.90']),
    ('2.8', 'Máquina de escrever para escrita em braille', ['8472.90.99']),
    ('2.9', 'Impressora de caracteres em braille para uso com microcomputadores', ['8443.32.22']),
    ('2.10', 'Equipamento sintetizador para reprodução em voz de sinais gerados por microcomputadores', ['8471.80.00']),
    ('3.1', 'Aparelho telefônico com teclado alfanumérico e visor luminoso para pessoas com deficiência auditiva', ['8517.1']),
    ('3.2', 'Relógio despertador vibratório e/ou luminoso', ['9103.10.00', '9105.11.00']),
    ('3.3', 'Unidades de entrada de dados tipo mouse controláveis pelo movimento dos olhos', ['8471.60.53']),
]:
    r('V', it, d, cs)

# ---------------- ANEXO VI ----------------
for it, d, cs in [
    ('1', 'Acetato de dextroalfatocoferol', ['2936.28.12']), ('2', 'Acetato de lisina', ['2922.41.90']),
    ('3', 'Acetato de potássio', ['2915.29.90']), ('4', 'Acetato de sódio', ['2915.29.10']),
    ('5', 'Acetato de zinco', ['2915.29.90']), ('6', 'Acetiltirosina', ['2922.50.39']),
    ('7', 'Ácido acético', ['2915.21.00']), ('8', 'Ácido ascórbico', ['2936.27.10']),
    ('9', 'Ácido aspártico', ['2922.49.90']), ('10', 'Ácido cítrico', ['2918.14.00']),
    ('11', 'Ácido fólico', ['2936.29.11']), ('12', 'Ácido glutâmico', ['2922.42.10']),
    ('13', 'Ácido málico', ['2918.19.90']), ('14', 'Ácido selenioso', ['2811.19.90']),
    ('15', 'Água para injeção', ['2002.10.00']), ('16', 'Alanilglutamina', ['2922.49.90']),
    ('17', 'Alanina', ['2922.49.90']), ('18', 'Albumina humana', ['3002.12.36']),
    ('19', 'Arginina', ['2925.29.19']), ('20', 'Asparagina', ['2922.49.90']),
    ('21', 'Bicarbonato de sódio', ['2836.30.00']), ('22', 'Biotina', ['2936.29.31']),
    ('23', 'Cianocobalamina', ['2936.26.10']), ('24', 'Cistina', ['2930.90.39']),
    ('25', 'Cloreto crômico', ['2827.39.93']), ('26', 'Cloreto de cálcio', ['2827.20.10', '2827.20.90']),
    ('27', 'Cloreto de magnésio', ['2827.31.10', '2827.31.90']), ('28', 'Cloreto de manganês', ['2827.39.95']),
    ('29', 'Cloreto de potássio', ['3104.20.10', '3104.20.90']), ('30', 'Cloreto de sódio', ['2501.00.90']),
    ('31', 'Cloreto de zinco', ['2827.39.98']), ('32', 'Cloridrato de piridoxina', ['2936.25.20']),
    ('33', 'Cloridrato de tiamina', ['2936.22.10']), ('34', 'Cocarboxilase', ['2936.22.90']),
    ('35', 'Colecalciferol', ['2936.29.21']), ('36', 'Ergocalciferol', ['2936.29.29']),
    ('37', 'Fenilalanina', ['2922.49.90']), ('38', 'Fitomenadiona', ['2936.29.40']),
    ('39-46', 'Fórmulas para dietas isentas de determinados aminoácidos e fórmula para dieta cetogênica', ['2106.90.90']),
    ('47-48', 'Fórmula hiperlipídica (TCM ou triheptanoína) e preparação líquida de trioleato/trierucato de glicerol', ['2202.99.00']),
    ('49-50', 'Fosfato de potássio dibásico e monobásico', ['2835.24.00']), ('51', 'Fosfato de sódio monobásico', ['2835.22.00']),
    ('52', 'Fosfato de tiamina', ['2936.22.90']), ('53', 'Fosfato sódico de riboflavina', ['2936.23.20']),
    ('54', 'Frutose', ['1702.50.00']), ('55', 'Glicerofosfato de sódio', ['2919.90.90']),
    ('56', 'Glicina', ['2922.49.10']), ('57', 'Gliconato de cálcio', ['2918.16.10']),
    ('58', 'Glicose', ['1702.30.11']), ('59', 'Histidina', ['2933.29.92']),
    ('60', 'Icodextrina', ['3505.10.00']), ('61', 'Iodeto de potássio', ['2827.60.12']),
    ('62', 'Isoleucina', ['2922.49.90']), ('63', 'Lecitina de ovo', ['2923.20.00']),
    ('64', 'Leucina', ['2922.49.90']), ('65', 'Levovalina', ['2922.49.90']),
    ('66', 'Lisina', ['2922.41.10']), ('67', 'Metionina', ['2930.40.10', '2930.40.90']),
    ('68', 'Nicotinamida', ['2936.29.52']), ('69', 'Palmitato de retinol', ['2936.21.13']),
    ('70', 'Prolina', ['2922.49.90']), ('71', 'Riboflavina', ['2936.23.10']),
    ('72', 'Selenito de sódio', ['2842.90.00']), ('73', 'Serina', ['2922.50.99']),
    ('74', 'Sorbitol', ['2905.44.00']), ('75', 'Sulfato de magnésio', ['2833.21.00']),
    ('76', 'Sulfato de zinco', ['2833.29.70']), ('77', 'Taurina', ['2922.49.90']),
    ('78', 'Tirosina', ['2922.50.39']), ('79', 'Tocoferol', ['2936.28.11']),
    ('80', 'Treonina', ['2922.50.99']), ('81', 'Triglicerídeos de cadeia média', ['1513.19.00', '1513.29.11']),
]:
    r('VI', it, d, cs)

# ---------------- ANEXO VII ----------------
r('VII', '1', 'Crustáceos (exceto lagostas e lagostim) e moluscos',
  ['0306.1', '0306.3', '0307.31.00', '0307.32.00', '0307.42.00', '0307.43', '0307.51.00', '0307.52.00', '0307.91.00', '0307.92.00'],
  ['0306.11', '0306.15.00', '0306.31.00', '0306.34.00', '0306.39.10'])
r('VII', '2', 'Leite fermentado, bebidas e compostos lácteos, em conformidade com a legislação específica', ['0403.20.00', '0403.90.00', '2202.99.00'])
r('VII', '3', 'Mel natural', ['0409.00.00'])
r('VII', '4', 'Farinha das posições 1101.00, 11.02, 11.05, 11.06 e 12.08 (ressalvados os produtos do Anexo I)', ['1101.00', '11.02', '11.05', '11.06', '12.08'], [], ['I'])
r('VII', '5', 'Grumos e sêmolas de cereais (ressalvados os produtos do Anexo I)', ['1103.11.00', '1103.19.00'], [], ['I'])
r('VII', '6', 'Grãos de cereais das subposições 1104.1 e 1104.2 (ressalvados os produtos do Anexo I)', ['1104.1', '1104.2'], [], ['I'])
r('VII', '7', 'Amido de milho', ['1108.12.00'])
r('VII', '8', 'Óleos de soja, de milho, canola e demais óleos vegetais, para consumo como alimento', ['1507.90', '15.08', '15.11', '15.12', '15.13', '15.14', '15.15'])
r('VII', '9', 'Massas alimentícias', ['1902.20.00', '1902.30.00'])
r('VII', '10', 'Sucos naturais de fruta ou de produtos hortícolas sem adição de açúcar ou edulcorantes e sem conservantes', ['20.09'])
r('VII', '11', 'Polpas de frutas ou de produtos hortícolas sem adição de açúcar ou edulcorantes e sem conservantes', ['20.08'])
r('VII', '12', 'Pão de forma', ['1905.90.10'])
r('VII', '13', 'Extrato de tomate', ['2002.90.00'])
r('VII', '14', 'Frutas, produtos hortícolas e demais produtos vegetais, sem adição de açúcar ou edulcorantes, dos capítulos 7 e 8 (ressalvadas as frutas de casca rija não regionais e os produtos dos Anexos I e XV)', ['07', '08'], ['07.11', '08.12', '0814.00.00'], ['I', 'XV'])
r('VII', '15', 'Cereais do capítulo 10 e sementes e frutos oleaginosos do capítulo 12 (ressalvados os produtos do Anexo I)', ['10', '12'], [], ['I'])
r('VII', '16', 'Produtos hortícolas apenas pré-cozidos ou cozidos em água ou vapor, sem adição de sal ou outras substâncias', ['20.04', '20.05', '2002.10.00'])
r('VII', '17', 'Fruta de casca rija regional, amendoins e outras sementes, apenas torrados ou cozidos, sem adição de sal ou outras substâncias', ['2008.1'])

# ---------------- ANEXO VIII ----------------
r('VIII', '1', 'Sabões de toucador', ['3401.11.90'])
r('VIII', '2', 'Dentifrícios', ['3306.10.00'])
r('VIII', '3', 'Escovas de dentes', ['9603.21.00'])
r('VIII', '4', 'Papel higiênico', ['4818.10.00'])
r('VIII', '5', 'Água sanitária', ['3808.94.19'])
r('VIII', '6', 'Sabões em barra', ['3401.19.00'])
r('VIII', '7', 'Fraldas e artigos higiênicos semelhantes, de qualquer matéria', ['9619.00.00'])

# ---------------- ANEXO IX (bens) ----------------
r('IX', '1', 'Biofertilizantes, conforme legislação específica', ['3101.00.00'])
r('IX', '2', 'Fertilizantes (adubos), conforme legislação específica', ['31', '3824.99.77', '3824.99.79', '3824.99.89'])
r('IX', '3', 'Corretivos de solo (inclusive condicionadores), remineralizadores e substratos para plantas, conforme legislação específica', ['25'])
r('IX', '4', 'Inoculantes, meios de cultura e outros microrganismos para uso agrícola', ['3002.49', '3002.90.00', '3821.00.00'])
r('IX', '5', 'Bioestimulantes e bioinsumos para controle fitossanitário', ['38.24', '3807.00.00', '12.11', '38.08'])
r('IX', '6', 'Inseticidas, fungicidas, herbicidas e demais defensivos, destinados diretamente ao uso agropecuário ou à fabricação de defensivo agropecuário', ['38.08', '3824.99.89'])
r('IX', '7', 'Calcário, resíduos vegetais e agroindustriais, turfa, cinzas e demais matérias-primas destinadas diretamente à fabricação de biofertilizantes, fertilizantes, corretivos, substratos, bioestimulantes ou biodefensivos',
  ['05.06', '1201.10.00', '1213.00.00', '1301.90.90', '1302.19.9', '1401.90.00', '1404.90.90', '2102.20.00', '23.02', '23.03', '2304.00', '2305.00.00', '23.06', '2308.00.00', '2703.00.00', '2839.90.10', '2839.90.50', '2922.4', '2930.40', '33.01', '3802.90.40', '3804.00', '3824.99.71', '4401.39.00', '4401.4', '4402.90.00', '4701.00.00', '5305.00.90', '6806.20.00'])
r('IX', '8', 'Ácidos, fosfatos de cálcio naturais, enxofre, hidróxido de sódio e carbonato dissódico destinados diretamente à fabricação de fertilizantes',
  ['2503.00.10', '2503.00.90', '2510.10.10', '2510.10.90', '2510.20.10', '2510.20.90', '2802.00.00', '2806.10.20', '2807.00.10', '2808.00.10', '2809.20.11', '2809.20.19', '2811.19.20', '2815.11.00', '2815.12.00', '2836.20.10', '2836.20.90', '2915.21.00'])
r('IX', '9', 'Enzimas preparadas para decomposição de matéria orgânica animal e vegetal', ['3507.90.4'])
r('IX', '10', 'Sementes (genética, básica, nativa, certificadas C1/C2, S1/S2 e crioulas), conforme legislação específica', ['07', '10', '12'])
r('IX', '11', 'Mudas de plantas e demais materiais propagativos de plantas e fungos', ['06.01', '06.02'])
r('IX', '12', 'Vacinas, soros e medicamentos de uso veterinário, exceto de animais domésticos', ['3002.12', '3002.15', '3002.42', '3002.90.00', '30.04'])
r('IX', '13', 'Aves de um dia, exceto as ornamentais', ['0105.1'])
r('IX', '14', 'Embriões e sêmen, congelado ou resfriado', ['0511.10.00', '0511.9'])
r('IX', '15', 'Reprodutores de raça pura, inclusive matrizes com registro genealógico', ['01.02', '01.03', '01.04'])
r('IX', '16', 'Ovos fertilizados', ['0407.1'])
r('IX', '17', 'Girinos e alevinos', ['0106.90.00'])
r('IX', '18', 'Rações para animais, concentrados, suplementos, aditivos, premix ou núcleo, exceto para animais domésticos', ['2309.90'])
r('IX', '19', 'Sementes e cereais destinados diretamente à fabricação de ração ou à alimentação animal, exceto de animais domésticos', ['10', '11', '12'])
r('IX', '20', 'Farelos, tortas e resíduos das indústrias alimentares destinados à fabricação de ração ou à alimentação animal, exceto de animais domésticos', ['23.01', '23.02', '23.03', '2304.00', '2305.00.00', '23.06', '2308.00.00'])
r('IX', '21', 'Alho em pó, sal mineralizado, farinhas de origem animal, calcário calcítico, gorduras e óleos e DL-Metionina destinados à fabricação de ração ou à alimentação animal, exceto de animais domésticos', ['02.10', '03.09', '0712.90.10', '15', '2501.00', '2521.00.00', '2930.40'])
r('IX', '35', 'Vinhaça', ['2303.30.00', '2303.20.00'])
# ANEXO IX (serviços - NBS)
for it, d, cs in [
    ('22', 'Serviços agronômicos', ['1.1410.90.00']),
    ('23', 'Serviços de técnico agrícola, agropecuário ou em agroecologia', ['1.1410.90.00']),
    ('24', 'Serviços veterinários para produção animal', ['1.1405.21.00', '1.1405.22.00', '1.1405.90.00']),
    ('25', 'Serviços de zootecnistas', ['1.1410.90.00']),
    ('26', 'Serviços de inseminação e fertilização de animais de criação', ['1.1405.22.00']),
    ('27', 'Serviços de engenharia florestal', ['1.1403.10.00']),
    ('28', 'Serviços de pulverização e controle de pragas', ['1.1901.10.00']),
    ('29', 'Serviços de semeadura, adubação, reparação de solo, plantio e colheita', ['1.1901.10.00']),
    ('30', 'Serviços de projetos para irrigação e fertirrigação', ['1.1403.29.00']),
    ('31', 'Serviços de análise laboratorial de solos, sementes, fitossanitários, água, bromatologia e sanidade animal', ['1.1404.41.00']),
    ('32', 'Licenciamento de direitos sobre cultivares', ['1.1105.10.00']),
    ('33', 'Cessão definitiva de direitos sobre cultivares', ['1.1109.10.00']),
]:
    r('IX', it, d, cs)

# ---------------- ANEXO X ----------------
for it, d, cs in [
    ('1', 'Licenciamento de direitos de autor e de direitos conexos', ['1.1103']),
    ('2', 'Licenciamento de direitos de obras literárias', ['1.1103.10.00']),
    ('3', 'Licenciamento de direitos de autor de obras cinematográficas', ['1.1103.31.00']),
    ('4', 'Licenciamento de direitos de autor de obras jornalísticas', ['1.1103.32.00']),
    ('5', 'Licenciamento de direitos conexos de artistas intérpretes ou executantes em obras audiovisuais', ['1.1103.34.00']),
    ('6', 'Licenciamento de direitos conexos de produtores de obras audiovisuais', ['1.1103.35.00']),
    ('7', 'Licenciamento de direitos de obras audiovisuais destinadas à televisão', ['1.1103.36']),
    ('8', 'Licenciamento de direitos de obras musicais e fonogramas', ['1.1103.4']),
    ('9', 'Cessão temporária de direitos de obras literárias', ['1.1106.10.00']),
    ('10', 'Cessão temporária de direitos de autor de obras cinematográficas', ['1.1106.31.00']),
    ('11', 'Cessão temporária de direitos de autor de obras jornalísticas', ['1.1106.32.00']),
    ('12', 'Cessão temporária de direitos conexos de artistas intérpretes ou executantes em obras audiovisuais', ['1.1106.34.00']),
    ('13', 'Cessão temporária de direitos conexos de produtores de obras audiovisuais', ['1.1106.35.00']),
    ('14', 'Cessão temporária de direitos de obras audiovisuais destinadas à televisão', ['1.1106.36']),
    ('15', 'Cessão temporária de direitos de obras musicais e fonogramas', ['1.1106.4']),
    ('16', 'Cessão definitiva de direitos de obras literárias', ['1.1107.10.00']),
    ('17', 'Cessão definitiva de direitos de obras cinematográficas', ['1.1107.31.00']),
    ('18', 'Cessão definitiva de direitos de obras jornalísticas', ['1.1107.32.00']),
    ('19', 'Cessão definitiva de direitos de obras musicais e fonogramas', ['1.1107.40.00']),
    ('20', 'Serviços de agências de notícias para jornais e periódicos', ['1.1704.10.00']),
    ('21', 'Serviços de agências de notícias para mídia audiovisual', ['1.1704.20.00']),
    ('22', 'Serviços de assistência e organização de convenções, feiras de negócios, exposições e outros eventos', ['1.1806.6']),
    ('23', 'Serviços de gravação de som em estúdio (produções nacionais)', ['1.2501.11.00']),
    ('24', 'Serviços de gravação de som ao vivo (produções nacionais)', ['1.2501.12.00']),
    ('25', 'Serviços de produção de programas de televisão, videoteipes e filmes', ['1.2501.21.00']),
    ('26', 'Serviços de produção de programas de rádio', ['1.2501.22.00']),
    ('27', 'Serviços de edição de obras audiovisuais (produções nacionais)', ['1.2501.31.00']),
    ('28', 'Serviços de duplicação e transferência de obras audiovisuais (produções nacionais)', ['1.2501.32.00']),
    ('29', 'Serviços de correção de cor e restauração digital de obras audiovisuais (produções nacionais)', ['1.2501.33.00']),
    ('30', 'Serviços de efeitos visuais em obras audiovisuais (produções nacionais)', ['1.2501.34.00']),
    ('31', 'Serviços de animação (produções nacionais)', ['1.2501.35.00']),
    ('32', 'Serviços de legendas, títulos e dublagem em obras audiovisuais (produções nacionais)', ['1.2501.36.00']),
    ('33', 'Serviços de projeto e edição de som em obras audiovisuais (produções nacionais)', ['1.2501.37.00']),
    ('34', 'Serviços de projeção de filmes', ['1.2501.50.00']),
    ('35', 'Serviços de produção audiovisual, de apoio e relacionados não classificados em subposições anteriores', ['1.2501.90.00']),
    ('36', 'Serviços de organização e promoção de atuações artísticas ao vivo', ['1.2502.10.00']),
    ('37', 'Serviços de produção e apresentação de atuações artísticas ao vivo, inclusive ingressos', ['1.2502.20.00']),
    ('38', 'Serviços de atuação artística', ['1.2503.10.00']),
    ('39', 'Serviços de autores, compositores, escultores, pintores e outros artistas, exceto atuação artística', ['1.2503.20.00']),
    ('40', 'Serviços de museus, inclusive mostras e coleções de arte', ['1.2504.11.00']),
    ('41', 'Serviços de reservas de ingressos para eventos de produções nacionais', ['1.1805.32.00']),
    ('42', 'Fotografias artísticas originais', ['4911.91.00']),
    ('43', 'Quadros, pinturas e desenhos, artísticos originais', ['9701.91.00']),
    ('44', 'Gravuras, estampas e litografias, artísticas originais', ['9702.90.00']),
    ('45', 'Produções originais de arte estatutária ou de escultura', ['9703.90.00']),
    ('46', 'Licenciamento de direitos conexos de artistas intérpretes ou executantes', ['1.1103.42.00']),
    ('47', 'Cessão temporária de direitos de autor e de direitos conexos', ['1.1106']),
    ('48', 'Cessão temporária de direitos conexos de artistas intérpretes ou executantes', ['1.1106.42.00']),
    ('55', 'Serviços de sonorização, iluminação, figurino, videografia e cenografia para atuações artísticas ao vivo (art. 139)', ['1.2502.30.00']),
    ('56', 'Serviços de locação, montagem e desmontagem de palcos (art. 139)', ['1.0105.70.00']),
    ('57', 'Serviços de apresentação e promoção de atuações artísticas, inclusive gestão de espaços (art. 139)', ['1.2502.90.00']),
]:
    r('X', it, d, cs)

# ---------------- ANEXO XI ----------------
for it, d, cs in [
    ('1.1', 'Segurança em Tecnologia da Informação (TI)', ['1.1501.20.00']),
    ('1.2', 'Serviços de projeto e desenvolvimento de aplicativos e programas em TI não classificados em subposições anteriores', ['1.1502.90.00']),
    ('1.3', 'Serviços de Tecnologia da Informação (TI) não classificados em subposições anteriores', ['1.1510.00.00']),
    ('1.13', 'Manutenção e reparação de veículos militares para uso pela segurança nacional', ['1.2001.35.00']),
    ('1.14', 'Manutenção e reparação de equipamentos militares para uso pela segurança nacional', ['1.2001.83.00']),
    ('2.1', 'Viatura operacional militar e suas partes e peças', ['8709']),
    ('2.2', 'Carro blindado e carro de combate e suas partes e peças', ['8710.00.00']),
    ('2.3', 'Outros veículos para uso pelos órgãos de Segurança Pública e das Forças Armadas, com especificação própria', ['8709']),
    ('2.4', 'Simuladores de veículos militares', ['9031.80.99']),
    ('2.5', 'Tratores para uso pelos órgãos de Segurança Pública e das Forças Armadas', ['8701']),
    ('2.6', 'Radares para uso militar', ['8526.10.00']),
    ('2.7', 'Foguetes para uso militar', ['9301.20.00']),
    ('2.8', 'Explosivos de emprego militar', ['3602.00.00', '9306']),
    ('2.9', 'Optrônicos', ['8525.89.29']),
    ('2.10', 'Rações operacionais', ['2106.90.30']),
    ('2.11-2.13', 'Minas marítimas, munições de calibre igual ou superior a 40 mm, bombas, torpedos, mísseis e foguetes', ['9306']),
    ('2.14', 'Aeronaves, inclusive VANT, para uso pela segurança nacional, e suas partes e peças', ['8802', '8806']),
    ('2.15', 'Veículos espaciais para uso pela segurança nacional', ['8802.60.00']),
    ('2.16', 'Paraquedas para uso pela segurança nacional', ['8804.00.00']),
    ('2.17-2.19', 'Aparelhos de lançamento/aterrissagem, simuladores de voo e equipamentos de apoio no solo para uso pela segurança nacional', ['8805']),
    ('2.20', 'Equipamentos de auxílio à comunicação, navegação e controle de tráfego aéreo para uso pela segurança nacional', ['9014.20']),
    ('2.21', 'Embarcações construídas no País e suas peças, partes e componentes de reparo', ['8901.20.00', '8906.10.00']),
    ('2.22-2.23, 2.26', 'Dispositivos de prevenção/detecção de intrusão (IPS/IDS) e firewalls', ['8517.62.59', '8471.49.00']),
    ('2.24', 'Dispositivos de autenticação (tokens, leitores biométricos) para segurança da informação', ['8523.52', '8471.90.14']),
    ('2.25', 'Equipamentos para criptografia', ['8471.50.90']),
    ('2.27', 'Switches e roteadores seguros', ['8517.62.34', '8517.62.4']),
    ('2.28', 'Dispositivos de comunicação criptografada', ['8517.62.7']),
    ('2.29-2.30', 'Unidades de armazenamento criptografadas e servidores de armazenamento seguro', ['8523.51']),
]:
    r('XI', it, d, cs)

# ---------------- ANEXO XII ----------------
r('XII', '1.1', 'Eletrocardiógrafos', ['9018.11.00'])
r('XII', '1.2-1.3, 14', 'Eletroencefalógrafos, aparelhos de eletrodiagnóstico (com as exceções do item 1.3) e monitor multiparâmetros', ['9018.19.80'])
r('XII', '2', 'Aparelhos de raios ultravioleta ou infravermelhos', ['9018.20'])
r('XII', '3', 'Artigos e aparelhos ortopédicos', ['9021.10.10'])
r('XII', '4', 'Artigos e aparelhos para fraturas', ['9021.10.20'])
r('XII', '5', 'Artigos e aparelhos de prótese, exceto os dentários', ['9021.3'], ['9021.39.91', '9021.39.99'])
r('XII', '6', 'Tomógrafo computadorizado', ['9022.12.00'])
r('XII', '7', 'Aparelhos de raio X, móveis', ['9022.13', '9022.14', '9022.19'], ['9022.19.91'])
r('XII', '8', 'Aparelho de radiocobalto (bomba de cobalto)', ['9022.21.10'])
r('XII', '9', 'Aparelho de crioterapia', ['9018.90.99'])
r('XII', '10', 'Aparelho de gamaterapia', ['9022.21.20'])
r('XII', '11', 'Aparelhos que utilizem radiações ionizantes para usos médicos, cirúrgicos, odontológicos ou veterinários', ['9022.21.90'])
r('XII', '12', 'Densímetros, areômetros, termômetros, pirômetros, barômetros, higrômetros e psicômetros', ['90.25'])
r('XII', '13', 'Respirador', ['9019.20.40'])
r('XII', '15', 'Bomba de infusão', ['9018.90.10'])
r('XII', '16', 'Aparelhos de diagnóstico por visualização de ressonância magnética', ['9018.13.00'])
r('XII', '17', 'Aparelhos de ultrassom', ['9018.12'])

# ---------------- ANEXO XIII ----------------
r('XIII', '1', 'Barra de apoio para pessoa com deficiência física', ['8302.41.00'])
r('XIII', '2.1', 'Cadeira de rodas sem mecanismo de propulsão', ['8713.10.00'])
r('XIII', '2.2', 'Cadeiras de rodas com motor e outros veículos para pessoas com incapacidade', ['8713.90.00'])
r('XIII', '3', 'Partes e acessórios exclusivos de cadeiras de rodas ou veículos para pessoas com deficiência', ['8714.20.00'])
r('XIII', '4', 'Aparelhos para facilitar a audição dos surdos, exceto partes e acessórios', ['9021.40.00'])
r('XIII', '5', 'Partes e acessórios de aparelhos para facilitar a audição dos surdos', ['9021.90.92'])
r('XIII', '6', 'Implantes cocleares', ['9021.90.19'])

# ---------------- ANEXO XV ----------------
r('XV', '1', 'Ovos da subposição 0407.2', ['0407.2'])
r('XV', '2', 'Produtos hortícolas das posições 07.01 a 07.10 (exceto cogumelos e trufas da subposição 0709.5 e do código 0710.80.00)', ['07.01', '07.02.00.00', '07.03', '07.04', '07.05', '07.06', '0707.00.00', '07.08', '07.09', '07.10'], ['0709.5', '0710.80.00'])
r('XV', '3', 'Frutas frescas ou refrigeradas e frutas congeladas sem adição de açúcar ou edulcorantes', ['08.03', '08.04', '08.05', '08.06', '08.07', '08.08', '08.09', '08.10', '08.11'])
r('XV', '4', 'Plantas e produtos de floricultura relativos à horticultura, cultivados para fins alimentares, ornamentais ou medicinais', ['06'])
r('XV', '5', 'Raízes e tubérculos da posição 07.14', ['07.14'])
r('XV', '6', 'Cocos da subposição 0801.1', ['0801.1'])

# ---------------- Artigos sem anexo ----------------
r('Art. 147', 'I a III', 'Tampões higiênicos, absorventes higiênicos internos ou externos (descartáveis ou reutilizáveis), calcinhas absorventes e coletores menstruais que atendam aos requisitos da Anvisa', ['9619.00.00'])
r('Art. 133', 'caput', 'Somente se o produto for medicamento registrado na Anvisa ou produzido por farmácia de manipulação (redução não se aplica sem esse registro). Ressalvados os medicamentos com alíquota zero do art. 146', ['30.03', '30.04'])

# ---------------- ANEXO XVII — Imposto Seletivo ----------------
IS = [
    ('Veículos', ['87.03'], [], ''),
    ('Veículos (exceto os caminhões)', ['8704.21', '8704.31', '8704.41.00', '8704.51.00', '8704.60.00', '8704.90.00'], [], 'Incide apenas se não for caminhão.'),
    ('Aeronaves', ['8802'], ['8802.60.00'], ''),
    ('Embarcações com motor', ['8903'], [], 'Incide apenas sobre embarcações com motor.'),
    ('Produtos fumígenos', ['2401', '2402', '2403', '2404'], [], ''),
    ('Bebidas alcoólicas', ['2203', '2204', '2205', '2206', '2208'], [], ''),
    ('Bebidas açucaradas', ['2202.10.00'], [], ''),
    ('Bens minerais', ['2601', '2709.00.10', '2711.11.00', '2711.21.00'], [], ''),
]
IS_RESSALVA = 'Ressalvados veículos, aeronaves e embarcações com características técnicas específicas para uso operacional das Forças Armadas ou dos órgãos de Segurança Pública.'
