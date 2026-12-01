def P(x0, y0, x1, y1, text, **kw):
    d = dict(x0=x0, y0=y0, x1=x1, y1=y1, text=text)
    d.update(kw)
    return d

BODY = dict(size=32, pitch=34)
H = dict(size=40, pitch=44, wght=500)
T = dict(size=38, pitch=40, italic=True, wght=600)
S = dict(size=36, pitch=40, italic=True, wght=600)   # subtitulo em italico

PAGES = {}

PAGES['1-1'] = [
    P(75, 40, 760, 86, "Capítulo 1: Como Usar um Computador", erase=(70, 38, 990, 85), **T),
    P(112, 114, 985, 252, "Sabemos como é difícil ser um **detetive de banco de dados**. Confie em nós, também já passamos por isso: levar olhares estranhos na rua; ouvir crianças rindo enquanto apontam para nós; ver a decepção crescer devagar nos olhos do meu pai ao descobrir que eu não era só um detetive – eu era um *detetive de banco de dados*.", **BODY),
    P(112, 262, 985, 400, "É verdade. As pessoas não se tornam detetives de banco de dados porque *querem* – elas se tornam porque *precisam*. Não têm mais nada. Essas almas desesperadas geralmente nem sabem usar um computador! Se isso soa como você, não se preocupe – vamos passar este primeiro capítulo no básico do básico.", **BODY),
    P(70, 404, 985, 446, "Detetive de Banco de Dados? O Que É Isso???", **H),
    P(112, 452, 985, 624, "Depois que o emocionante trabalho de campo termina, os dados e as provas coletados são enviados para processamento. Quem são os azarados que precisam processar todos esses dados? Isso mesmo: os detetives de banco de dados! Esses coitados usam os dados processados para preencher os mandados de prisão que autorizam a detenção permanente de um suspeito.", **BODY),
    P(66, 626, 985, 676, "Certo... O Que É um Computador?", **H),
    P(112, 673, 985, 845, "Computadores são aparelhos complicados, então não tem problema se você não sabe o que são. Quando você usa um computador, na verdade está interagindo com o **sistema operacional** dele. O sistema operacional usado pelo Departamento de Polícia de Los Zorangeles se chama **CopOS** e vem com nove aplicativos diferentes que serão úteis na sua jornada de combate ao crime.", **BODY),
    P(68, 850, 985, 900, "Os Aplicativos do CopOS", **H),
    P(116, 903, 985, 1008, "Para abrir um aplicativo no CopOS, *clique duas vezes* no *ícone* do aplicativo. Para mover um ícone, *clique e arraste* o ícone até o local desejado. Vamos ver os aplicativos um de cada vez.", **BODY),
    P(157, 1030, 985, 1070, "Desligar (Novo!)", **S),
    P(157, 1068, 985, 1140, "Adicionado no CopOS v5.3.1, este aplicativo permite que você finalmente desligue o computador.", **BODY),
    P(157, 1152, 985, 1194, "Configurações", **S),
    P(157, 1193, 985, 1232, "Altere as configurações de áudio e vídeo (incluindo o seu plano de fundo!)", **BODY),
]

def TITLE(text):
    return P(75, 40, 900, 86, text, erase=(70, 38, 990, 85), dy=-4, **T)

def ENT(x, ty, ty1, dy1, title, desc, w=985, tsz=None):
    """entrada: titulo italico (ty..ty1) + descricao (ty1..dy1)"""
    return [P(x, ty, w, ty1, title, **S), P(x, ty1 - 2, w, dy1, desc, **BODY)]

CH1 = "Capítulo 1: Como Usar um Computador"
PAGES['1-2'] = [TITLE(CH1)] \
  + ENT(158, 114, 156, 224, "Tocador de Música Livre de Royalties (Novo!)", "Devido a cortes drásticos no orçamento, só podemos oferecer música livre de royalties para você ouvir. Aproveite!") \
  + ENT(158, 232, 273, 312, "Navegador Web", "Navegue na internet! Requer permissão do seu supervisor.") \
  + ENT(158, 324, 361, 400, "Manual de Instruções", "Aprenda o que é preciso para se tornar um hábil detetive de banco de dados.") \
  + ENT(158, 410, 449, 486, "Mensagens", "Veja as mensagens do seu supervisor. Esperamos que sejam boas!") \
  + ENT(158, 493, 531, 603, "Prender Suspeito", "Escreva e envie mandados de prisão. Cada mandado só pode ser enviado uma vez, então tenha certeza absoluta.") \
  + ENT(158, 606, 645, 684, "Bloco de Notas", "Escreva anotações para acompanhar suas investigações!") \
  + ENT(155, 695, 735, 774, "Explorador de Pistas", "Veja as pistas do caso atual.") \
  + ENT(155, 780, 819, 888, "Pesquisar Tabelas", "Pesquise nas tabelas baixadas usando consultas SQL. Aprenderemos mais sobre isso no próximo capítulo.") \
  + ENT(152, 896, 938, 1046, "Tabelas", "Veja os dados dos resultados de busca e das tabelas baixadas. Tabelas com o *ícone de cadeado* significam que a tabela não pode ser modificada. Tabelas sem o ícone de cadeado oferecem mais opções ao *clicar com o botão direito*.") \
  + [P(416, 1052, 970, 1228, "Por exemplo, ao clicar com o botão direito nesta tabela à esquerda, vemos a opção de renomeá-la ou de excluí-la da área de trabalho de vez. Ah, desculpe, estamos nos adiantando – ainda nem explicamos o que é uma tabela!", **BODY)]

PAGES['1-3'] = [TITLE(CH1),
  P(69, 114, 985, 152, "O Que É uma Tabela?", **H),
  P(112, 160, 985, 298, "Tabelas mantêm as coisas acima do chão para não se espalharem por aí. O mesmo vale para os dados! Resumindo, tabelas são uma forma de armazenar *dados estruturados*. Como detetive de banco de dados, você vai encarar muitas tabelas, então espero que isso soe divertido. Foi assim que passei minha lua de mel, afinal! Haha,", **BODY),
  P(112, 296, 470, 332, "só brincando – não sou casado.", **BODY),
  P(112, 350, 468, 552, "Aqui está um exemplo do que você veria ao abrir uma tabela. Veja as palavras na barra de título – a parte azul. Esse é o *nome da tabela*. Por coincidência, o nome", **BODY),
  P(112, 552, 985, 660, "desta tabela é [[o:table_name]]! Quais as chances? Logo abaixo do nome da tabela há uma linha de **nomes de colunas**, que mostra o que cada coluna representa. Esta tabela tem duas colunas: [[r:column_1]] e [[r:column_2]].", **BODY),
  P(111, 672, 985, 810, "Abaixo de cada nome de coluna há uma série de valores que correspondem àquela coluna. Juntos, os valores das colunas no mesmo eixo horizontal formam uma **linha**. Cada linha representa uma entidade única naquela tabela. Por exemplo, se você tivesse uma tabela chamada [[o:people]], podemos supor que cada linha representa uma única pessoa.", **BODY),
  P(68, 812, 985, 862, "Resumo do Capítulo", **H),
  P(106, 864, 985, 1038, "Ser detetive de banco de dados não é fácil. Sabe-se que encarar dados reduz a expectativa de vida mais do que trabalhar em minas de carvão ou operar máquinas pesadas. Então, por que fazemos isso? Por que dedicamos tantas horas preciosas das nossas vidas a isso? Se você descobrir a resposta, ^^POR FAVOR^^ nos avise, pois também estamos tentando entender.", **BODY),
  P(47, 1082, 600, 1136, "Aqui vai uma dica de mestre!", erase=(44, 1080, 610, 1137), size=50, pitch=52, italic=True, wght=500, color=(0, 0, 128)),
  P(57, 1138, 603, 1245, "Você pode clicar em um valor de uma tabela para copiá-lo para a área de transferência! Depois, é só colar o valor copiado pressionando *Ctrl+V*.", erase=(52, 1138, 606, 1250), **BODY),
]

CH2 = "Capítulo 2: Lidando com Dados"
PAGES['2-1'] = [TITLE(CH2),
  P(108, 116, 985, 352, "Detetives de banco de dados não ficam só olhando para tabelas. Claro, isso é *a maior parte* do que fazemos... por horas a fio... dia após dia... mas não é *tudo* o que fazemos. Também *interagimos* com tabelas. Essa etapa é uma parte importante de ser detetive de banco de dados, pois nos permite encontrar os dados específicos que queremos encarar. Para isso, vamos aprender **SQL**, também conhecido como **Structured Query Language** (Linguagem de Consulta Estruturada), para usar no nosso aplicativo **Pesquisar Tabelas** e formalizar a destruição das nossas vidas em breve miseráveis.", **BODY),
  P(73, 358, 985, 408, "Palavras-chave e Consultas", **H),
  P(105, 408, 985, 582, "Para usar SQL, precisamos aprender algumas palavras mágicas que mantêm essa linguagem unida. Essas palavras mágicas se chamam **palavras-chave**, e com as palavras-chave e frases certas podemos escrever uma frase mágica que nos dá os dados que queremos. Essas frases mágicas são conhecidas como **consultas**, e todas as consultas que você escrever como detetive de banco de dados começarão com a próxima palavra.", **BODY),
  P(106, 640, 985, 780, "Imagine uma máquina de garra no seu parque de diversões favorito da infância. Agora imagine controlar essa garra para pegar o seu brinquedo de pelúcia favorito e soltá-lo lá embaixo para você pegar. Agora que você está motivado com esse exemplo totalmente sem relação, vamos falar sobre a palavra-chave {m:SELECT} e como ela é usada.", **BODY),
  P(106, 790, 985, 862, "{m:SELECT} é a palavra-chave que permite escolher as colunas que você quer ver no resultado final. Basta escrever os nomes das colunas depois da palavra", **BODY),
  P(466, 862, 985, 962, "{m:SELECT}. Por exemplo, se eu quisesse apenas as colunas [[r:first_name]] e [[r:last_name]] desta tabela, minha consulta começaria assim:", **BODY),
  P(466, 1096, 985, 1204, "Se você quiser selecionar todas as colunas sem escrever o nome de cada uma, basta usar o caractere asterisco ([[k:*]]).", **BODY),
]
PAGES['2-2'] = [TITLE(CH2),
  P(102, 240, 985, 382, "As duas instruções {m:SELECT} acima dariam o mesmo resultado! Porém, instruções {m:SELECT} geralmente não bastam para uma consulta completa – também precisamos especificar de onde vêm essas colunas... puxa, se ao menos tivéssemos uma palavra-chave para isso!", **BODY),
  P(102, 430, 985, 532, "{m:FROM} permite especificar quais *tabelas* estão sendo selecionadas e aparece depois da instrução {m:SELECT}. Como esses exemplos usam nomes de colunas da tabela [[o:people]], nossa instrução {m:FROM} precisa incluir o nome dessa tabela.", **BODY),
  P(106, 534, 520, 668, "Nossa consulta agora deve ficar parecida com a consulta à direita. Repare que o nome da tabela está colorido de {O:laranja} e os nomes das colunas agora estão de {R:vermelho}!", **BODY),
  P(106, 668, 985, 706, "Isso mostra que o nosso sistema reconhece esses nomes de colunas e de tabelas.", **BODY),
  P(106, 716, 985, 856, "Acredite ou não, isso é tudo de que precisamos para uma consulta completa! Infelizmente, os resultados não são muito interessantes. Normalmente queremos filtrar as linhas que não são relevantes para o que estamos procurando, o que, infelizmente, é algo que o SQL não suporta.", **BODY),
  P(102, 904, 985, 1042, "Brincadeira! Isso é suportado pela instrução {m:WHERE}. Essa instrução permite especificar quais linhas você quer ver no resultado final. Isso é feito escrevendo *condições* que o resultado final precisa satisfazer. As condições geralmente seguem um padrão como este:", **BODY),
  P(215, 1044, 465, 1090, "{c:nome da coluna}", size=38, pitch=40, italic=True),
  P(480, 1044, 640, 1090, "{p:operador}", erase=(462, 1042, 642, 1092), size=38, pitch=40, italic=True),
  P(640, 1044, 900, 1090, "{g:valor da condição}", size=38, pitch=40, italic=True),
  P(105, 1092, 985, 1230, "Por enquanto, o único operador que você precisa conhecer é o operador de igualdade (=). Esse operador garante que todos os valores da coluna {c:nome da coluna} sejam iguais ao {g:valor da condição} no resultado final. Ao filtrar colunas que são texto, o {g:valor da condição} precisa estar entre aspas simples ou duplas.", **BODY),
]
PAGES['2-3'] = [TITLE(CH2),
  P(506, 157, 985, 262, "Esta consulta à esquerda inclui apenas pessoas cujo sobrenome é {b:Booper}! Essa condição diferencia *maiúsculas de minúsculas*.", **BODY),
  P(506, 334, 985, 408, "Já esta consulta inclui apenas pessoas com a idade de {g:90}.", **BODY),
  P(506, 474, 985, 614, "Esta consulta combina as condições acima usando a palavra-chave {m:AND}. Se quiséssemos incluir mais condições, bastaria adicionar outra palavra-chave {m:AND}!", **BODY),
  P(96, 636, 985, 738, "Repare que os valores de texto acima aparecem em {b:azul} quando digitados no **Pesquisar Tabelas**, enquanto os valores numéricos aparecem em {g:verde}. Isso deve deixar claro se um valor é um *valor de texto* ou um *valor numérico*.", **BODY),
  P(83, 744, 985, 786, "Datas", **H),
  P(99, 786, 985, 888, "Um tipo de valor armazenado como número é a **data do calendário**. As datas do calendário são armazenadas no formato **AAAAMMDD** como um *único número*. Isso significa que 25 de dezembro de 1995 será armazenado como {g:19951225}.", **BODY),
  P(80, 896, 985, 944, "Resumo do Capítulo", **H),
  P(104, 945, 985, 1082, "A esta altura, você aprendeu a escrever uma consulta SQL completa! Como SQL é uma linguagem, você agora é – no mínimo – bilíngue. Sinta-se à vontade para dizer às outras pessoas que você fala vários idiomas! Falando em termos legais, você não estará mentindo! (o que é ilegal)", **BODY),
  P(47, 1082, 760, 1138, "Aqui vai uma dica de mestre!", erase=(44, 1080, 770, 1139), size=50, pitch=52, italic=True, wght=500, color=(0, 0, 128)),
  P(57, 1140, 745, 1250, "Se você travar, não tenha medo de pedir ajuda ao seu assistente! Se achar o conselho do assistente pouco útil, é só pedir de novo. Você pode receber um conselho mais detalhado na próxima vez que perguntar!", erase=(52, 1140, 750, 1252), **BODY),
]

CH3 = "Capítulo 3: Combinando Conhecimento"
NAVY = (10, 10, 110)
TIP = dict(erase=(44, 1080, 530, 1139), size=50, pitch=52, italic=True, wght=500, color=(0, 0, 128))
PAGES['3-1'] = [TITLE(CH3),
  P(120, 116, 985, 258, "Poucos detetives de banco de dados chegam a este capítulo. Na verdade, 99% dos detetives de banco de dados nem têm as habilidades para terminar o primeiro capítulo! E nem aprendemos ainda como combinar várias tabelas! Estamos trabalhando só com uma!!!", **BODY),
  P(121, 320, 985, 494, "Imagine que temos duas tabelas que queremos combinar em uma. Podemos querer fazer isso por vários motivos, sendo o maior deles que é MUITO DIVERTIDO!!! Tabelas só devem ser combinadas quando compartilham uma coluna em comum. Quando existe uma coluna compartilhada, podemos usar a palavra-chave {m:JOIN} para colar as tabelas.", **BODY),
  P(122, 502, 342, 702, "Aqui temos duas tabelas que compartilham uma coluna. Podemos usar {m:JOIN} nelas com a consulta abaixo.", **BODY),
  P(598, 735, 985, 912, "A instrução {m:JOIN} vem depois da instrução {m:FROM}. Na instrução {m:JOIN}, especificamos os nomes das outras tabelas com as quais queremos combinar.", **BODY),
  P(598, 958, 985, 1066, "Você também pode adicionar uma instrução {m:WHERE} escrevendo-a logo depois da instrução {m:JOIN}.", **BODY),
]
PAGES['3-2'] = [TITLE(CH3),
  P(120, 166, 985, 268, "Ao usar {m:JOIN}, você também precisa especificar quais colunas quer juntar com {m:ON}. Você pode fazer isso colocando um operador de igualdade entre as duas colunas compartilhadas para formar uma condição.", **BODY),
  P(121, 282, 985, 456, "Para nomes de colunas compartilhados, também é preciso especificar de qual tabela eles vêm. Isso pode ser feito adicionando o nome da tabela e um ponto antes do nome da coluna. Por exemplo, [[o:table1]].[[r:id]] usa a coluna [[r:id]] da [[o:table1]]. Porém, se escrever o nome completo da tabela parece trabalho demais, então olha só, tenho a palavra-chave certa para você!", **BODY),
  P(117, 506, 985, 580, "Você pode usar a palavra-chave {m:AS} para dar apelidos aos nomes de tabelas ou de colunas selecionadas. Essa palavra-chave também não é realmente necessária!", **BODY),
  P(120, 798, 985, 836, "Ambas as consultas acima funcionam do mesmo jeito!", **BODY),
  P(83, 845, 985, 892, "Mais Operadores!", **H),
  P(125, 893, 985, 996, "Agora que estamos vendo tabelas mais complicadas, devemos ampliar nossa caixa de ferramentas de operadores! Observe que os quatro primeiros operadores da lista abaixo só fazem sentido quando usados com *valores numéricos*.", **BODY),
  P(175, 1002, 400, 1034, "CONDIÇÃO", erase=(170, 1002, 420, 1033), dy=-9, size=33, pitch=34, italic=True, wght=500),
  P(510, 1002, 760, 1034, "TRADUÇÃO", erase=(500, 1002, 780, 1033), dy=-9, size=33, pitch=34, italic=True, wght=500),
  P(443, 1047, 860, 1085, "coluna é *menor ou igual* a 10", color=NAVY, size=30, pitch=32),
  P(443, 1087, 860, 1125, "coluna é *menor que* 10", color=NAVY, size=30, pitch=32),
  P(443, 1127, 860, 1165, "coluna é *maior ou igual* a 10", color=NAVY, size=30, pitch=32),
  P(443, 1168, 860, 1206, "coluna é *maior que* 10", color=NAVY, size=30, pitch=32),
  P(443, 1208, 860, 1246, "coluna é *diferente* de 10", color=NAVY, size=30, pitch=32),
]
PAGES['3-3'] = [TITLE(CH3),
  P(86, 114, 985, 152, "Que Horas São?", **H),
  P(140, 160, 985, 332, "Algumas tabelas têm colunas que representam a *hora*. A hora é exibida em formato de 24 horas **HHMM**, onde **HH** representa a hora e **MM** representa o minuto. Porém, devido a limitações do CopOS, o zero à esquerda não pode ser exibido. Isso significa, por exemplo, que *1:05 da manhã* será exibido como {g:105}. *00:00* será exibido como {g:0}.", **BODY),
  P(93, 346, 985, 396, "Resumo do Capítulo", **H),
  P(146, 402, 985, 504, "Não vou mentir: foi bastante coisa. Se você está se sentindo confuso ou sobrecarregado e simplesmente não está se divertindo agora, não fique assim. Na verdade, você é legalmente obrigado a estar se divertindo muito!", **BODY),
  P(47, 1082, 530, 1138, "Aqui vai uma dica de mestre!", **TIP),
  P(57, 1138, 525, 1250, "Salve os resultados das suas consultas usando a opção **Salvar Tabela** no canto inferior esquerdo do aplicativo **Pesquisar Tabelas**.", erase=(52, 1140, 528, 1252), **BODY),
]

CH4 = "Capítulo 4: Tudo Sobre Agregação"
HDR = dict(size=33, pitch=34, italic=True, wght=500, dy=-9)
PAGES['4-1'] = [TITLE(CH4),
  P(113, 118, 985, 258, "Agora você já deve ser extremamente habilidoso em filtrar dados de tabelas! Mas não fique orgulhoso demais, sua jornada está só começando. Na verdade, você deveria estar se sentindo vazio por dentro para garantir que haja espaço para todos os conceitos legais de SQL que você está prestes a aprender!", **BODY),
  P(79, 260, 985, 308, "Agregação", **H),
  P(110, 310, 985, 460, "Funções de agregação são uma forma de ver informações gerais sobre as colunas de uma tabela. Se você sempre quis saber quais são os maiores ou menores valores de uma coluna, as funções de agregação são para você! Essas funções (exceto {m:COUNT}) só funcionam em colunas numéricas.", size=32, pitch=37),
  P(148, 464, 420, 496, "FUNÇÃO DE AGR.", erase=(140, 464, 420, 494), **HDR),
  P(532, 464, 800, 496, "DESCRIÇÃO", erase=(520, 464, 800, 494), **HDR),
  P(428, 506, 890, 546, "Encontra o maior valor em *coluna*", color=NAVY, size=32, pitch=37),
  P(428, 546, 890, 584, "Encontra o menor valor em *coluna*", color=NAVY, size=32, pitch=37),
  P(428, 584, 890, 622, "Calcula a soma de todos os valores em *coluna*", color=NAVY, size=32, pitch=37),
  P(428, 622, 890, 660, "Calcula o valor médio de *coluna*", color=NAVY, size=32, pitch=37),
  P(430, 660, 890, 698, "Encontra a quantidade de linhas em *coluna*", color=NAVY, size=32, pitch=37),
  P(81, 708, 985, 860, "Abaixo está um exemplo de consulta usando funções de agregação na tabela [[o:example]]. Por enquanto, as funções de agregação só podem aparecer na instrução {m:SELECT} **sem outras colunas**. Em outras palavras, quando você tiver funções de agregação na consulta, deve ter **APENAS** funções de agregação (por enquanto!)", size=32, pitch=37),
  P(262, 1066, 845, 1102, "O resultado da execução desta consulta pode ser visto abaixo.", erase=(258, 1066, 850, 1104), **BODY),
]
PAGES['4-2'] = [TITLE(CH4),
  P(77, 118, 985, 166, "Juntando Várias Tabelas", **H),
  P(117, 172, 408, 412, "Se você sabe juntar duas tabelas, juntar três é fácil! Juntar quatro também. E CINCO! E SEIS!!! À direita está um exemplo de consulta com um {m:JOIN} contendo três tabelas.", **BODY),
  P(119, 414, 985, 518, "^^Cuidado!^^ Quando qualquer tabela é combinada com outras, o resultado só terá valores **que são compartilhados entre todas as tabelas**. Por exemplo, se a [[o:table1]] tem um valor de [[r:id]] que está faltando na [[o:table2]], esse [[r:id]] *não aparecerá* no resultado final.", **BODY),
  P(116, 516, 690, 772, "O diagrama de Venn à direita ilustra melhor o que esse {m:JOIN} captura, com cada círculo representando o conteúdo completo de cada tabela. Em SQL, isso também é chamado de {m:INNER JOIN}. Existem outros tipos de instruções {m:JOIN}, mas não se preocupe com eles – são complicados demais para um detetive de banco de dados comum entender!", **BODY),
  P(548, 780, 972, 812, "É isso que a instrução JOIN captura!", erase=(548, 782, 968, 810), fill_at=(560, 790), color=(255, 255, 255), size=29, pitch=30, italic=True, dy=-5),
  P(80, 772, 500, 830, "Resumo do Capítulo", erase=(76, 776, 480, 828), **H),
  P(116, 836, 985, 975, "Quando escrevi minha primeira função de agregação, meus olhos se encheram de lágrimas. Não de alegria – mas de tristeza, pois eu tinha acabado de ser despejado do meu apartamento. Porém, a ideia de aprender algo que ajudaria meu departamento a bater a meta mensal *me fez* sentir melhor. Espero que você sinta o mesmo!", **BODY),
  P(47, 1080, 535, 1136, "Aqui vai uma dica de mestre!", erase=(44, 1080, 535, 1139), size=44, pitch=46, italic=True, wght=500, color=(0, 0, 128)),
  P(57, 1138, 515, 1206, "Se quiser salvar e usar depois os resultados de uma função de agregação, lembre-se de dar a ela", erase=(52, 1140, 520, 1207), **BODY),
  P(57, 1207, 700, 1246, "um apelido prático para facilitar a seleção depois!", erase=(52, 1208, 705, 1250), **BODY),
]

CH5 = "Capítulo 5: Atividades em Grupo"
PAGES['5-1'] = [TITLE(CH5),
  P(107, 116, 985, 256, "No capítulo anterior, você pode ter ficado decepcionado porque as funções de agregação nos deram apenas um valor para uma coluna inteira. Não tema! Embora a decepção seja um sentimento que nós, Detetives de Banco de Dados, conhecemos bem, este é um raro caso em que a nossa decepção é totalmente infundada!", **BODY),
  P(105, 308, 985, 484, "{m:GROUP BY} nos permite juntar todas as linhas que compartilham um valor de coluna em comum em uma única linha. Isso nos permite encontrar os resultados de funções de agregação *para cada valor único dentro da coluna agrupada*. Por exemplo, digamos que queríamos encontrar a idade do membro mais velho *de cada família* (representada pelo seu [[r:last_name]]). Veja como seria essa consulta:", **BODY),
  P(110, 704, 700, 742, "Abaixo está uma visualização do que essa consulta está fazendo!", erase=(105, 704, 700, 742), **BODY),
  P(512, 1084, 985, 1186, "Repare que sobra *apenas uma linha* para cada valor único de [[r:last_name]]. Todos os valores duplicados da coluna agrupada foram removidos.", erase=(506, 1084, 990, 1190), **BODY),
]
PAGES['5-2'] = [TITLE(CH5),
  P(104, 116, 985, 254, "Você pode imaginar a instrução {m:GROUP BY} “esmagando” as linhas que estão sendo agrupadas como uma panqueca, deixando para trás apenas a coluna agrupada e os resultados das funções de agregação. Essa palavra-chave vem ^^logo depois^^ do {m:FROM} e do {m:WHERE}.", **BODY),
  P(72, 262, 985, 310, "Vários Grupos", **H),
  P(106, 312, 985, 480, "Acredite ou não, você pode agrupar várias colunas ao mesmo tempo! Por exemplo, se estivéssemos tentando encontrar a combinação de sabores de sorvete que as pessoas mais gostaram, poderíamos usar {m:GROUP BY} [[r:flavor1]] e [[r:flavor2]] e encontrar a nota média de cada par! Para a maior parte do seu tempo como Detetive de Banco de Dados, porém, você provavelmente só precisará agrupar uma *única coluna*.", **BODY),
  P(25, 658, 560, 692, "Resulta na nota média de todas as combinações de sabores", erase=(20, 658, 562, 694), size=30, pitch=32, italic=True),
  P(88, 724, 600, 792, "AVISO!", erase=(80, 728, 560, 790), color=(255, 255, 255), size=64, pitch=66, italic=True, wght=700, dy=-6),
  P(20, 796, 985, 1040, "^^Você não pode usar^^ {m:SELECT} ^^em colunas não agrupadas e não agregadas quando a sua consulta contém funções de agregação ou um^^ {m:GROUP BY}. Na implementação do SQL usada pelo CopOS, sempre que você usa funções de agregação ou {m:GROUP BY}, qualquer coluna selecionada que não esteja agrupada ou agregada resultará em um **valor aleatório**[[k:*]]. Por exemplo, a consulta abaixo nos dará um valor aleatório para a coluna [[r:first_name]], pois ela não está em um {m:GROUP BY} nem faz parte de uma função de agregação. Para uma explicação detalhada de por que isso acontece, veja a última página deste capítulo.", erase=(14, 796, 990, 1040), **BODY),
  P(222, 1244, 770, 1280, "A coluna [[r:first_name]] no resultado será ^^aleatória^^.", erase=(215, 1246, 770, 1282), size=30, pitch=32),
]

TIP44 = dict(size=44, pitch=46, italic=True, wght=500, color=(0, 0, 128))
PAGES['5-3'] = [TITLE(CH5),
  P(108, 163, 985, 270, "Outra forma de encontrar o maior ou o menor valor de uma tabela sem agregações é usar a instrução {m:ORDER BY}, que ordena uma tabela com base em uma coluna especificada. ^^Essa palavra-chave vem no final da consulta.^^", **BODY),
  P(358, 294, 985, 402, "Esta consulta à esquerda ordena a tabela [[o:families]] com base na coluna [[r:age]] em **ordem crescente**, com a menor idade aparecendo primeiro e a maior por último.", **BODY),
  P(363, 470, 985, 577, "Se você quiser ver o maior valor primeiro, pode ordenar em **ordem decrescente** usando a palavra-chave {m:DESC} depois do nome da coluna.", **BODY),
  P(83, 638, 985, 676, "MATEMÁTICA!!!", **H),
  P(106, 686, 985, 860, "Talvez você fique animado ao saber que podemos colocar ^^MATEMÁTICA^^ dentro das nossas consultas! ^^Expressões matemáticas podem ser usadas em qualquer^^ **condição**^^, inclusive dentro de funções de agregação!^^ Isso significa que podemos usar matemática em qualquer lugar onde usamos um nome de coluna. Neste capítulo, você só precisará usar matemática nas instruções {m:SELECT} e {m:WHERE}.", **BODY),
  P(106, 862, 502, 1036, "Aqui está um exemplo de consulta usando matemática nas instruções {m:SELECT} e {m:WHERE}. Esta consulta resulta em todas as somas de *coluna1* e *coluna2* que são menores que {g:10}.", **BODY),
  P(47, 1064, 530, 1114, "Aqui vai uma dica de mestre!", erase=(44, 1062, 528, 1116), **TIP44),
  P(45, 1122, 505, 1228, "Ícones de tabela demais na sua área de trabalho? Clique e arraste sobre cada tabela que você quer excluir e exclua todas de uma vez!", erase=(40, 1120, 512, 1232), **BODY),
]
OP = dict(color=(20, 20, 130), size=31, pitch=34)
PAGES['5-4'] = [TITLE(CH5),
  P(553, 118, 985, 262, "Aqui está um exemplo de consulta que usa matemática dentro de uma função de agregação! Esta consulta encontra a maior soma de [[r:column1]] e [[r:column2]].", **BODY),
  P(105, 272, 692, 380, "À direita está uma tabela com todos os operadores matemáticos que o SQL suporta. Espero que você conheça todos eles, exceto o último!", **BODY),
  P(712, 268, 945, 298, "OPERADORES", erase=(708, 268, 944, 299), size=29, pitch=30, italic=True, wght=500, dy=-2),
  P(768, 312, 940, 348, "Adição", erase=(765, 312, 942, 348), **OP, italic=True),
  P(768, 350, 940, 386, "Subtração", erase=(765, 350, 942, 386), **OP, italic=True),
  P(768, 388, 940, 424, "Divisão", erase=(765, 388, 942, 424), **OP, italic=True),
  P(768, 425, 940, 461, "Multiplicação", erase=(765, 425, 942, 461), **OP, italic=True),
  P(768, 462, 940, 498, "Módulo", erase=(765, 462, 942, 498), **OP, italic=True),
  P(82, 394, 700, 440, "O Operador Módulo: %", **H),
  P(106, 443, 692, 513, "O operador *módulo* age como um divisor, mas em vez disso fornece o *resto* depois que a divisão termina.", **BODY),
  P(106, 514, 985, 650, "Por exemplo, ^^30 % 8 resulta em 6^^ pois o 8 cabe inteiro no 30 três vezes, com resto 6. Um exemplo de quando esse operador é útil é se você quiser saber se um número é par ou ímpar! Se um número é par, então ^^número % 2^^ resulta em 0, pois números pares são divisíveis por 2 sem resto.", **BODY),
  P(82, 658, 985, 700, "Precisão da Divisão", **H),
  P(106, 706, 985, 946, "Há um detalhe importante sobre como o SQL lida com divisão – ^^a divisão funciona de forma diferente entre números^^ **sem** ^^casas decimais^^ (números inteiros) ^^e números^^ **com** ^^casas decimais^^. Por exemplo, ^^1 / 100^^ **resulta em 0** (já que o 100 cabe zero vezes no 1), mas ^^1.0 / 100^^ **resulta em .01** (já que 1.0 tem uma casa decimal, estamos dizendo ao SQL que o resultado pode ter casas decimais). Em outras palavras, se você está recebendo resultados inesperados ao dividir dois números, talvez precise adicionar uma casa decimal em algum lugar!", **BODY),
  P(82, 962, 560, 1010, "Outras Funções", **H),
  P(108, 1014, 558, 1232, "Você pode usar a função {m:POW} para encontrar a *potência ou expoente* de um número, e a função {m:SQRT} para encontrar a *raiz quadrada* de um número! Ainda não encontrei utilidade para essas funções, mas tenho certeza de que a hora vai chegar.", **BODY),
  P(590, 1062, 985, 1096, "Esta consulta nos dá {g:2} elevado à potência {g:3}.", erase=(585, 1062, 990, 1098), size=29, pitch=31),
  P(590, 1212, 985, 1246, "Esta consulta nos dá a raiz quadrada de {g:9}.", erase=(585, 1210, 990, 1248), size=29, pitch=31),
]
PAGES['5-5'] = [TITLE(CH5),
  P(59, 120, 985, 170, "Resumo do Capítulo", **H),
  P(90, 175, 985, 314, "Se você gosta de grupos, eu recomendo fortemente entrar no grupo de apoio *Detetives de Banco de Dados com Depressão e Alcoolismo Grave*! Começamos esse grupo nos perguntando o que todo detetive de banco de dados tem em comum e, no fim das contas, a resposta é tristeza e desespero incessantes.", **BODY),
  P(47, 324, 985, 384, "Informação Suplementar Super Opcional", erase=(44, 324, 990, 384), size=54, pitch=56, italic=True, wght=500, color=(0, 0, 128), dy=-2),
  P(40, 388, 985, 458, "Então por que não funciona quando você usa {m:SELECT} em colunas não agrupadas e não agregadas quando a consulta contém uma função de agregação ou um {m:GROUP BY}?", **BODY),
  P(348, 468, 985, 578, "Vamos primeiro olhar uma consulta de agregação simples como a da esquerda – o resultado dela será uma tabela com ^^uma^^ linha contendo a soma de todos os valores de [[r:col1]].", **BODY),
  P(40, 634, 528, 772, "Com isso em mente, com apenas uma linha na tabela de resultado, o que [[r:col2]] na consulta à direita deveria resultar? A resposta não é exatamente clara.", **BODY),
  P(316, 782, 985, 1056, "Se esta é a tabela [[o:example]], não faz muito sentido escolher um desses valores de [[r:col2]] em vez de outro. O SQLite (a implementação do SQL usada pelo CopOS) resolve isso nos dando o valor de [[r:col2]] da última linha que ele olhou ao terminar de calcular a função de agregação. Para nós, esse resultado de [[r:col2]] *poderia muito bem ser aleatório*, já que o valor dele depende do comportamento exato de como o SQLite executa o cálculo das funções de agregação.", **BODY),
  P(36, 1068, 985, 1244, "A mesma lógica vale para colunas agrupadas. Quando você usa {m:GROUP BY}, sua consulta diz que você só quer *uma linha por valor da coluna agrupada*. Se você selecionar uma coluna não agrupada e não agregada nesse caso, o SQLite não sabe qual valor de coluna dentro do grupo escolher, então o SQLite simplesmente escolhe o último valor de coluna que olhou ao terminar de processar o grupo.", **BODY),
]

CH6 = "Capítulo 6: Se Divertindo"
CH7 = "Capítulo 7: Sobrecarga de Operadores"
BLUE = dict(color=(3, 3, 255))
PAGES['6-1'] = [TITLE(CH6),
  P(114, 117, 985, 258, "Todo mundo conhece as duplas icônicas de manteiga de amendoim e geleia, sal e pimenta, macarrão e queijo, e o Departamento de Polícia de Los Zorangeles e NÃO cometer brutalidade policial. É estranho, então, que a dupla icônica do próprio SQL não seja tão conhecida: as palavras-chave {m:GROUP BY} e {m:HAVING}.", **BODY),
  P(114, 308, 985, 482, "Assim como a instrução {m:WHERE}, a instrução {m:HAVING} filtra as linhas que não atendem às condições dadas. O que torna essa palavra-chave diferente é que o {m:HAVING} é aplicado *depois* que os valores das colunas são agrupados, o que significa que **podemos ter condições que incluem funções de agregação!** Veja um exemplo de consulta usando a tabela [[o:families]] do capítulo anterior:", **BODY),
  P(110, 708, 592, 916, "A tabela [[o:old_result]] à direita é o resultado da consulta acima *sem* a instrução {m:HAVING}. Comparada à tabela [[o:having_result]], você pode ver que a instrução {m:HAVING} simplesmente filtra os resultados da instrução {m:GROUP BY}.", **BODY),
  P(112, 926, 985, 1002, "Para deixar clara a diferença, as instruções {m:WHERE} filtram *valores individuais de colunas*, enquanto as instruções {m:HAVING} filtram *valores de funções de agregação*.", **BODY),
  P(87, 1008, 700, 1056, "Resumo do Capítulo", **H),
  P(116, 1060, 985, 1200, "Santo Zoran! Essa foi a última palavra-chave que você precisa saber! Certo, pode ser que haja mais palavras-chave que você vai aprender no próximo capítulo, mas o que você aprendeu até agora cobre a maior parte do que vai precisar para uma longa e saudável carreira como detetive de banco de dados. Isso **não** é algo de que se orgulhar.", **BODY),
]
PAGES['7-1'] = [TITLE(CH7),
  P(106, 116, 985, 256, "Agora que você aprendeu todos os principais componentes de uma consulta SQL, seu trabalho está feito! Você aprendeu tudo! Hahaha, brincadeira. Imagine se fosse assim... haha..... *a vida é um inferno*. Sempre há mais a aprender... então vamos aprender mais operadores e entrar em mais detalhes sobre como os operadores funcionam!!!", **BODY),
  P(110, 320, 985, 492, "Em vez de usar o operador de igualdade para selecionar colunas que correspondem *exatamente* a um valor de texto, podemos usar o operador {m:LIKE} para selecionar colunas que *contêm* parte de um valor de texto. Esse operador pode ser útil quando não sabemos exatamente o que queremos selecionar, mas *sabemos* certas palavras ou caracteres que o resultado final deve ter. Veja abaixo um exemplo de como ele é usado:", **BODY),
  P(589, 496, 985, 708, "Esta consulta pega todos os primeiros nomes que começam com a letra {B:S}. O caractere de porcentagem (%) representa o resto do texto. Se esta condição {m:LIKE} usasse {B:“%S”}, a consulta pegaria todos os primeiros nomes", **BODY),
  P(110, 714, 985, 786, "que *terminam* com a letra {B:S}. Sem o caractere de porcentagem, o operador {m:LIKE} funcionaria da mesma forma que o operador de igualdade.", **BODY),
  P(112, 836, 985, 972, "Diferente da palavra-chave {m:AND}, que garante que *todas* as condições combinadas sejam verdadeiras para cada linha do resultado final, combinar condições com a palavra-chave {m:OR} garante que *apenas uma* das condições precisa ser verdadeira para cada linha do resultado final.", **BODY),
  P(78, 986, 985, 1036, "Ordem das Operações", **H),
  P(116, 1040, 985, 1116, "O SQL segue a ordem padrão das operações (também chamada de *precedência*), em que os operadores são avaliados da *esquerda para a direita* na seguinte ordem:", size=32, pitch=38),
  P(145, 1118, 995, 1156, "1. qualquer operador dentro de **parênteses**", **BODY),
  P(145, 1155, 995, 1193, "2. operadores de **multiplicação**, **divisão** e **módulo** (o que vier primeiro.)", size=30, pitch=34),
  P(145, 1192, 995, 1230, "3. **adição** e **subtração** (o que vier primeiro.)", **BODY),
]
PAGES['7-2'] = [TITLE(CH7),
  P(105, 112, 985, 184, "Ao avaliar condições nas instruções {m:WHERE} ou {m:HAVING}, a palavra-chave {m:AND} é avaliada *antes* da palavra-chave {m:OR}. Por exemplo, dê uma", **BODY),
  P(105, 183, 562, 314, "olhada na tabela à direita. Se tivéssemos uma consulta como a de baixo, o resultado seria a *mesma tabela*, pois o {m:AND} é avaliado primeiro.", **BODY),
  P(111, 528, 985, 608, "Isso pode ser visualizado adicionando parênteses em volta das condições ao lado do operador {m:AND}, como abaixo. A consulta acima e a de baixo são idênticas.", **BODY),
  P(107, 802, 985, 976, "Se quisermos avaliar a palavra-chave {m:OR} primeiro, precisaremos colocar parênteses em volta das condições [[r:column1]] e [[r:column2]]. O mesmo vale para equações matemáticas – se você espera que operadores de menor precedência (como a adição) sejam avaliados antes de operadores de maior precedência (como a multiplicação), use parênteses!", **BODY),
  P(108, 1032, 985, 1070, "Ao selecionar colunas, a palavra-chave {m:DISTINCT} pode ser usada para garantir que", **BODY),
  P(108, 1070, 558, 1234, "nenhuma linha duplicada apareça no resultado final. {m:DISTINCT} também pode ser usada dentro de funções de agregação para aplicar a função apenas a valores únicos dentro de uma coluna.", **BODY),
]

CH8 = "Capítulo 8: Self Joins e Self Joins"
PAGES['7-3'] = [TITLE(CH7),
  P(110, 114, 480, 252, "Por exemplo, esta consulta à direita nos dá a quantidade total de primeiros nomes na tabela [[o:people]] sem contar os duplicados.", **BODY),
  P(72, 266, 700, 314, "Resumo do Capítulo", **H),
  P(112, 321, 985, 594, "Uau... você aprendeu tanta coisa sobre SQL! Aprender sobre todos esses operadores, instruções e conceitos diferentes... você está bem? Talvez queira considerar ir mais devagar. Aprender tudo isso de uma vez pode ser conhecimento concentrado demais para uma pessoa processar, quanto mais para um *detetive de banco de dados*. Isso pode resultar em *supercapacitação neuronal*, a causa de morte nº 1 entre nós, detetives de banco de dados. Isso se deve à nossa atividade cerebral anormalmente escassa, já que pessoas da nossa profissão têm 75% menos neurônios que pessoas normais.", **BODY),
]
PAGES['8-1'] = [TITLE(CH8),
  P(114, 117, 985, 258, "Se você gostou de ler este livro, deve ir com calma e saborear este capítulo, já que é o último. Se você odiou ler este livro (o que é bem mais provável), também deve ir com calma neste capítulo, saboreando a sensação de que não vai precisar ler mais nenhuma dessas bobagens!!!", **BODY),
  P(79, 270, 985, 318, "Self Joins", **H),
  P(112, 318, 985, 386, "Você pode usar {m:JOIN} em uma tabela com qualquer outra tabela – *inclusive ela mesma*! Isso é útil quando você quer encontrar a relação entre *linhas dentro da mesma tabela*.", **BODY),
  P(449, 388, 985, 580, "Por exemplo, olhe a consulta à esquerda. Ela encontra todos os pares de pessoas em que uma tem exatamente o dobro da idade da outra. Como todos os dados de que precisamos estão em uma só tabela, podemos fazer isso com um self {m:JOIN}.", **BODY),
  P(451, 580, 985, 616, "Ao fazer {m:JOIN} de duas tabelas diferentes, sempre", **BODY),
  P(111, 616, 985, 784, "usamos {m:JOIN ON} nas colunas que compartilham valores em comum entre as tabelas, como colunas de ID. Quando juntamos uma tabela com ela mesma, porém, nossa condição de {m:JOIN} deve definir a *diferença entre as linhas que estamos tentando encontrar*. Na consulta acima, a diferença que estamos tentando encontrar são pessoas que têm exatamente o dobro da idade de outra pessoa.", **BODY),
  P(494, 792, 985, 998, "Quando juntamos uma tabela com ela mesma, estamos juntando uma tabela com outra *cópia* dela mesma. A tabela [[o:p1]] é a cópia da tabela que conterá as pessoas com metade da idade das que estão na [[o:p2]]. Olhe as tabelas à esquerda, que ilustram como é esse processo de self join.", **BODY),
]
PAGES['8-2'] = [TITLE(CH8),
  P(103, 150, 575, 258, "Você pode ver uma linha com um valor de coluna que parece vazio. Não se preocupe – esse valor é {m:NULL}!", **BODY),
  P(103, 256, 985, 360, "Isso significa que esse valor de coluna *não existe*. Por exemplo, a tabela [[o:example]] contém meus motivos para viver – eu não tenho nenhum, então esse valor é {m:NULL}! Você pode verificar se um valor de coluna é {m:NULL} usando os operadores {m:IS} ou {m:IS NOT}.", **BODY),
  P(66, 526, 495, 554, "Encontra todos *sem* motivo para viver.", erase=(62, 524, 496, 556), size=26, pitch=30),
  P(540, 526, 985, 554, "Encontra todos *com* motivo para viver.", erase=(536, 524, 990, 556), size=26, pitch=30),
  P(100, 608, 985, 796, "Às vezes é mais fácil procurar o *oposto* do que você está tentando encontrar. Digamos que temos duas tabelas com as mesmas colunas da tabela [[o:people]], chamadas [[o:suspects]] e [[o:citizens]], em que cada suspeito é um cidadão. Digamos também que estamos tentando encontrar todos os [[o:citizens]] que ^^não^^ são [[o:suspects]]. Nesse caso, encontrar o oposto (todos os [[o:citizens]] que são [[o:suspects]]) é fácil – basta", erase=(96, 602, 990, 797), **BODY),
  P(102, 797, 645, 826, "usar {m:SELECT} em todos os valores da tabela [[o:suspects]].", erase=(98, 798, 650, 826), **BODY),
  P(103, 833, 650, 1098, "Com a palavra-chave {m:EXCEPT}, podemos usar os resultados dessa consulta para nos ajudar a encontrar o que realmente queremos. A palavra-chave {m:EXCEPT} nos permite subtrair os resultados de uma consulta dos de outra. Coloque essa palavra-chave entre duas consultas para remover os resultados da *consulta de baixo* dos resultados da *consulta de cima*. Em outras palavras, é a consulta de cima menos a consulta de baixo.", erase=(98, 828, 656, 1100), **BODY),
  P(105, 1100, 650, 1200, "Porém, para que uma linha seja removida usando a palavra-chave {m:EXCEPT}, a *linha inteira* precisa existir nos resultados das *duas* consultas.", **BODY),
  P(648, 1084, 985, 1140, "Esta consulta resulta em todos os [[o:citizens]] que não são [[o:suspects]].", erase=(640, 1082, 990, 1142), size=28, pitch=30),
]
PAGES['8-3'] = [TITLE(CH8),
  P(105, 112, 985, 246, "Isso significa que é importante ser muito intencional sobre o que você seleciona com {m:SELECT}, pois isso pode mudar o resultado final da sua consulta. Ou seja, ao usar a instrução {m:EXCEPT}, você provavelmente não vai querer selecionar todas as colunas.", **BODY),
  P(80, 258, 985, 304, "PARABÉNS!", erase=(76, 256, 700, 306), color=(60, 60, 220), size=40, pitch=44, wght=500, dy=-2),
  P(113, 312, 985, 484, "O que você sente agora que chegou ao fim? É uma sensação de alegria, agora que tudo acabou? Ou talvez de vazio, agora que não há mais nada para ler? Para citar nosso grande líder Zoran: “*não sorria porque acabou. Chore porque aconteceu.*” Em sua genialidade, nosso grande líder Zoran resumiu como é finalmente aprender SQL.", **BODY),
]
