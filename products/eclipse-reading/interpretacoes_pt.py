# -*- coding: utf-8 -*-
"""
BirthHour — Leitura Pessoal dos Eclipses de Agosto 2026
Biblioteca de interpretação (PT). Tom: honesto, directo, sem previsões.
Cada bloco termina com uma pista prática. Tratamento por "tu".
"""

# ---------------------------------------------------------------------------
# Eclipse SOLAR (Lua Nova) — 12 Ago 2026, 20°01' Leão — por casa natal
# ---------------------------------------------------------------------------
SOLAR_CASA = {
    1: (
        "O eclipse solar cai na tua **Casa 1** — o corpo, a presença, a forma como te apresentas ao mundo. "
        "Uma Lua Nova eclipsada aqui costuma marcar o início de um capítulo em que a pergunta central és tu: "
        "o que queres começar em teu nome, sem pedir licença. Não é um convite à reinvenção dramática; é um convite "
        "a ajustar a imagem à pessoa que já te tornaste.\n\n"
        "*Pista prática:* nas semanas à volta do eclipse, repara no que te pedem que sejas — e no que respondes. "
        "Uma mudança pequena e visível (no corpo, no nome que dás ao que fazes) vale mais do que uma promessa grande."
    ),
    2: (
        "O eclipse solar cai na tua **Casa 2** — recursos, dinheiro, aquilo a que chamas teu, e o valor que atribuis "
        "ao teu próprio trabalho. Eclipses aqui não deitam contas abaixo; mudam a régua com que medes o que é suficiente. "
        "Algo na relação entre o que ganhas e o que vales pede um recomeço.\n\n"
        "*Pista prática:* escreve, sem editar, a resposta a esta pergunta: \"o que é que eu continuo a cobrar barato — "
        "em dinheiro ou em tempo?\" A resposta costuma ser o tema do semestre."
    ),
    3: (
        "O eclipse solar cai na tua **Casa 3** — palavra, aprendizagem, irmãos, o teu bairro de rotinas e conversas. "
        "Uma Lua Nova eclipsada aqui abre um ciclo em torno de comunicar diferente: dizer o que ficou por dizer, "
        "estudar o que ficou por estudar, ou mudar a conversa com alguém próximo.\n\n"
        "*Pista prática:* há uma conversa que tens adiado. O eclipse não a tem por ti — mas as semanas seguintes "
        "são terreno fértil para a ter com menos drama do que temes."
    ),
    4: (
        "O eclipse solar cai na tua **Casa 4** — casa, família, raízes, a base a partir da qual tudo o resto se constrói. "
        "Eclipses aqui mexem nos alicerces: mudanças de casa, de dinâmica familiar, ou simplesmente da ideia que fazes "
        "de \"chegar a casa\". O que começa agora tende a redefinir onde e com quem descansas.\n\n"
        "*Pista prática:* uma decisão doméstica que parecia distante pode tornar-se concreta. Trata do chão antes do telhado: "
        "resolve primeiro o que te dá segurança, depois o que te dá estatuto."
    ),
    5: (
        "O eclipse solar cai na tua **Casa 5** — criação, amor, filhos, prazer, aquilo que fazes com a tua assinatura. "
        "Uma Lua Nova eclipsada aqui acende um ciclo novo naquilo que amas fazer — e pede-lhe seriedade: um projecto criativo "
        "que passa de hobby a compromisso, uma relação que pede definição, um desejo antigo que volta com prazo.\n\n"
        "*Pista prática:* escolhe UMA coisa que te dá gozo genuíno e trata-a, durante seis meses, como se fosse trabalho "
        "a sério. É esse o convite deste eclipse — não mais leveza, mais intenção."
    ),
    6: (
        "O eclipse solar cai na tua **Casa 6** — trabalho de todos os dias, saúde, rotinas, o corpo enquanto instrumento. "
        "Eclipses aqui raramente são glamorosos e quase sempre são úteis: recomeça-se a maneira de trabalhar, de dormir, "
        "de tratar do corpo. O que mudares agora em pequeno compõe em grande.\n\n"
        "*Pista prática:* não reformules a vida toda. Escolhe um hábito-âncora (sono, treino, a primeira hora do dia) "
        "e muda só esse. O resto tende a alinhar por arrasto."
    ),
    7: (
        "O eclipse solar cai na tua **Casa 7** — parcerias, casamento, contratos, o outro com quem constróis. "
        "Uma Lua Nova eclipsada aqui abre um capítulo nas relações de igual para igual: uma parceria que começa, "
        "uma que se redefine, ou a percepção nova do que precisas de um aliado — no amor ou no negócio.\n\n"
        "*Pista prática:* repara em quem aparece (ou reaparece) nas duas semanas à volta do eclipse. "
        "Não assines nada às pressas; observa primeiro quem age como parceiro e quem só o diz."
    ),
    8: (
        "O eclipse solar cai na tua **Casa 8** — partilha profunda: dinheiro conjunto, intimidade, heranças, dívidas, "
        "aquilo que se entrega e se recebe quando há confiança. Eclipses aqui mexem no que está entrelaçado com outros. "
        "Algo pede renegociação — de recursos ou de vulnerabilidade.\n\n"
        "*Pista prática:* é boa altura para pôr em dia o que está partilhado: contas conjuntas, acordos tácitos, "
        "aquilo que dás por garantido na intimidade. Clareza aqui é um acto de cuidado, não de frieza."
    ),
    9: (
        "O eclipse solar cai na tua **Casa 9** — horizonte largo: estudos maiores, viagens, publicação, o sentido que "
        "dás às coisas. Uma Lua Nova eclipsada aqui costuma abrir a porta a um ciclo de expansão de mapa — literal ou mental. "
        "Uma convicção antiga pode não sobreviver ao que vais aprender.\n\n"
        "*Pista prática:* diz sim a uma coisa que te estica o mapa — um curso, uma viagem, um livro difícil. "
        "A tua visão do mundo está a pedir mais espaço; dá-lho de forma concreta."
    ),
    10: (
        "O eclipse solar cai na tua **Casa 10** — carreira, reputação, o teu nome no mundo. Eclipses aqui marcam "
        "viragens de rumo profissional: um papel novo, uma saída, uma ambição que finalmente se assume em voz alta. "
        "O que começa agora define a próxima etapa do que és em público.\n\n"
        "*Pista prática:* se a pergunta \"para onde vai isto?\" anda contigo há meses, o eclipse põe-na em cima da mesa. "
        "Não precisas da resposta toda — precisas do primeiro passo verificável."
    ),
    11: (
        "O eclipse solar cai na tua **Casa 11** — comunidade, amigos, redes, os projectos que só existem em grupo, "
        "e o futuro que imaginas para ti. Uma Lua Nova eclipsada aqui renova o círculo: entram pessoas novas, "
        "saem pertenças que já eram só hábito.\n\n"
        "*Pista prática:* olha para os teus grupos (reais e digitais) e pergunta: \"isto ainda me leva para onde quero ir?\" "
        "Um sim entusiasmado a um círculo novo vale mais do que dez presenças mornas."
    ),
    12: (
        "O eclipse solar cai na tua **Casa 12** — o quarto mais interior da casa: descanso, retiro, o que se faz longe "
        "dos olhos, o que se encerra antes de algo novo nascer. Eclipses aqui trabalham em silêncio: menos acontecimentos, "
        "mais limpeza de fundo. É um fim de ciclo disfarçado de pausa.\n\n"
        "*Pista prática:* não forces arranques novos nas semanas do eclipse. Protege tempo vazio, dorme mais, "
        "termina o que está a meio. O próximo capítulo agradece o terreno limpo."
    ),
}

# ---------------------------------------------------------------------------
# Eclipse LUNAR (Lua Cheia) — 28 Ago 2026 — eixo por casa da LUA (Peixes)
# chave = casa onde cai a Lua do eclipse; texto cobre o eixo casa/casa oposta
# ---------------------------------------------------------------------------
LUNAR_EIXO = {
    1: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 1 – Casa 7**: tu e o outro. Algo vem à luz sobre o equilíbrio "
        "entre o que cedes nas relações e o que guardas para ti. Lua Cheia é colheita: um padrão relacional torna-se "
        "visível — e, visto, deixa de mandar tanto.\n\n"
        "*Pista prática:* se sentires a tensão entre \"eu\" e \"nós\" nestes dias, não decidas no pico. Nomeia o padrão, "
        "deixa a poeira assentar uma semana, e só depois conversa."
    ),
    2: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 2 – Casa 8**: o meu e o nosso. Vem à luz algo sobre dinheiro, "
        "valor ou partilha — uma conta que fecha, um acordo que se revela, uma dependência que já não se justifica.\n\n"
        "*Pista prática:* faz as contas a sério nestes dias — não por medo, por clareza. O que os números mostrarem "
        "é o tema a resolver no próximo semestre."
    ),
    3: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 3 – Casa 9**: o perto e o longe, o detalhe e o sentido. "
        "Algo que estudavas, escrevias ou adiavas dizer chega a ponto de colheita. Uma ideia pede publicação; "
        "uma convicção pede revisão.\n\n"
        "*Pista prática:* termina e entrega — o texto, a mensagem, o capítulo. Coisas ditas a tempo valem o dobro "
        "das perfeitas fora de tempo."
    ),
    4: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 4 – Casa 10**: casa e carreira, raiz e telhado. Vem à luz "
        "o custo real do equilíbrio entre os dois — o que a ambição pede à base, e a base à ambição. Algo neste braço "
        "de ferro conclui-se agora.\n\n"
        "*Pista prática:* se tens sacrificado sistematicamente um dos lados, estes dias mostram-te a factura. "
        "Não é para pagar de uma vez — é para renegociar as prestações."
    ),
    5: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 5 – Casa 11**: o que crias sozinho e o que constróis em grupo. "
        "Um projecto criativo, uma relação ou algo ligado a filhos chega a um ponto de viragem visível — e o grupo "
        "à tua volta reage.\n\n"
        "*Pista prática:* celebra o que fica concluído, mesmo imperfeito. E repara quem aplaude de verdade: "
        "é o teu público real, não o imaginado."
    ),
    6: (
        "A Lua Cheia eclipsada acende o teu eixo **Casa 6 – Casa 12**: o produzir e o recuperar. Vem à luz o custo "
        "do teu ritmo actual — o corpo apresenta o relatório. Não é castigo; é informação. Algo na rotina "
        "cumpriu o seu papel e pede encerramento.\n\n"
        "*Pista prática:* trata estes dias como fecho de época: conclui o que está a meio, marca descanso a sério, "
        "e larga UMA obrigação que já só existe por inércia."
    ),
}
# eixos 7-12 mapeiam para os mesmos textos com a perspectiva invertida
for _h, _op in [(7, 1), (8, 2), (9, 3), (10, 4), (11, 5), (12, 6)]:
    LUNAR_EIXO[_h] = LUNAR_EIXO[_op]

# ---------------------------------------------------------------------------
# Aspectos do eclipse a pontos natais — significado por ponto + tom por família
# ---------------------------------------------------------------------------
PONTO_SIGNIFICADO = {
    "sun": "**o teu Sol** — o centro da tua identidade e vitalidade",
    "moon": "**a tua Lua** — as tuas necessidades emocionais e o teu porto seguro",
    "mercury": "**o teu Mercúrio** — a tua mente, palavra e forma de aprender",
    "venus": "**a tua Vénus** — o que amas, o que valorizas e como te ligas",
    "mars": "**o teu Marte** — a tua energia, coragem e forma de agir",
    "jupiter": "**o teu Júpiter** — a tua expansão, sorte trabalhada e sentido de possibilidade",
    "saturn": "**o teu Saturno** — a tua estrutura, responsabilidade e maturidade",
    "uranus": "**o teu Urano** — a tua necessidade de liberdade e mudança",
    "neptune": "**o teu Neptuno** — a tua imaginação, fé e permeabilidade",
    "pluto": "**o teu Plutão** — o teu poder de transformação profunda",
    "asc": "**o teu Ascendente** — a porta de entrada da tua personalidade",
    "mc": "**o teu Meio-do-Céu** — a tua direcção pública e vocação",
}

ASPECTO_TOM = {
    "conjunction": (
        "toca em cheio",
        "Este é o contacto mais forte que um eclipse pode fazer: funde o tema do eclipse com esta parte de ti. "
        "O que este ponto representa entra oficialmente no capítulo que agora começa."
    ),
    "opposition": (
        "faz oposição a",
        "O eclipse ilumina esta parte de ti a partir do lado oposto — através dos outros, das circunstâncias, "
        "do espelho. A tensão é real mas informativa: mostra o que precisa de ser equilibrado, não eliminado."
    ),
    "square": (
        "faz quadratura com",
        "Há fricção entre o tema do eclipse e esta parte de ti — o tipo de fricção que obriga a mexer. "
        "Desconfortável, sim; e é precisamente por isso que costuma produzir a mudança mais concreta."
    ),
    "trine": (
        "faz trígono com",
        "O tema do eclipse flui a favor desta parte de ti. É apoio discreto: as portas abrem-se sem estrondo, "
        "e é fácil não reparar. Usa-o deliberadamente em vez de o deixar passar."
    ),
    "sextile": (
        "faz sextil com",
        "Há uma oportunidade tranquila entre o tema do eclipse e esta parte de ti — do género que só funciona "
        "se lhe deres um empurrão. O céu oferece a porta; abri-la é contigo."
    ),
}

# ---------------------------------------------------------------------------
# Textos fixos do relatório
# ---------------------------------------------------------------------------
INTRO = (
    "## Antes de começares\n\n"
    "Este relatório lê **dois eclipses** contra o teu mapa natal: o **eclipse solar total de 12 de agosto** "
    "e o **eclipse lunar de 28 de agosto de 2026**. As posições são calculadas com efemérides reais "
    "(Swiss Ephemeris) para o momento exacto de cada eclipse — nada aqui é genérico do teu signo solar.\n\n"
    "Uma nota honesta, como é costume na BirthHour: um eclipse **não prevê acontecimentos**. É uma lente — "
    "amplifica temas que já estão em movimento na tua vida e acelera o que já estava maduro. Os astrólogos "
    "trabalham com uma janela de influência de algumas semanas antes a alguns meses depois. Lê o que se segue "
    "como um mapa de terreno, não como uma sentença: diz-te onde olhar, nunca o que vai acontecer.\n"
)

ARCO = (
    "## O arco entre os dois eclipses\n\n"
    "Os dois eclipses funcionam como um par: a **Lua Nova eclipsada de dia 12 abre** um tema — planta algo que "
    "se desenvolve ao longo de meses — e a **Lua Cheia eclipsada de dia 28 traz algo à luz** — conclui, revela, "
    "liberta. As duas semanas entre um e outro são o período de digestão: costuma ser um tempo em que a vida "
    "anda depressa e as decisões parecem urgentes.\n\n"
    "*Pista prática para o mês:* o que começares perto de dia 12, deixa-o crescer sem o apertar. O que terminar "
    "perto de dia 28, deixa-o ir sem o reabrir. E evita, se puderes, tomar decisões irreversíveis nos dois ou "
    "três dias exactos de cada eclipse — a luz aí é forte mas instável.\n"
)

METODO = (
    "## Método e honestidade\n\n"
    "Posições calculadas com o Swiss Ephemeris para os momentos exactos das sizígias: eclipse solar a "
    "**12 de agosto de 2026, 17:36 UTC** (20°01' de Leão) e eclipse lunar a **28 de agosto de 2026, 04:18 UTC** "
    "(Sol a 4°54' de Virgem, Lua a 4°54' de Peixes). Casas em Placidus a partir da tua hora e local de nascimento. "
    "Consideramos apenas aspectos com orbe até 5° dos luminares do eclipse aos teus pontos natais — os contactos "
    "abaixo de 2° são os que mais pesam.\n\n"
    "A astrologia que fazemos é simbólica, não preditiva. Se este relatório te for útil, será como espelho e "
    "calendário de atenção — não como oráculo. — **BirthHour**\n"
)
