# Calendário de conteúdo REP CONTROL TEX — dezembro/2026 e janeiro/2027
# Horários em Brasília (UTC-3). Highlight nos títulos: [texto]

TAGS = "#representantecomercial #representantetextil #industriatextil #confeccao #malharia #gestaodevendas #repcontroltex"
TAGS2 = "#representantecomercial #representantetextil #textil #vendasb2b #gestaocomercial #comissao #repcontroltex"
TAGS_FEST = "#representantecomercial #representantetextil #industriatextil #repcontroltex"

POSTS = [
# ───────── FASE 1 · CONTAGEM PARA O LANÇAMENTO ─────────
dict(id="p01", data="2026-12-07", hora="12:00", fase="Contagem", formato="Post", tema="Comissão conferida (kit 1, pronto)",
     pronto="post-comissao.jpg", slides=[],
     legenda=f"""Sua comissão está chegando inteira? 🤔

Fábrica paga a menos, atrasa ou esquece um pedido. No meio de tanta planilha, isso passa batido e o dinheiro fica pelo caminho.

O REP CONTROL TEX confere cada comissão, pedido por pedido, e avisa quando o valor não bate ou quando o prazo vence.

🚀 Lançamento em 18 de dezembro. Pré-cadastro no link da bio.

{TAGS}"""),

dict(id="p02", data="2026-12-09", hora="12:00", fase="Contagem", formato="Reels", tema="Vídeo 'Controle' (kit 1, pronto)",
     pronto="reels-controle.mp4", slides=[],
     legenda=f"""Você vende. O app cuida do resto. 🎬

Pedidos, comissões, agenda e carteira de clientes num lugar só, no celular e no computador.

Faltam 9 dias para o lançamento. Garanta seu lugar no pré-cadastro: link na bio.

{TAGS}"""),

dict(id="p03", data="2026-12-11", hora="12:00", fase="Contagem", formato="Carrossel", tema="Como funciona em 3 passos",
     slides=[
        dict(k="hero", theme="dark", eyebrow="Do pedido à comissão", title="Como o REP CONTROL TEX funciona em [3 passos]", sub="Pronto para usar no primeiro dia. Arraste →", cta="Arraste para ver"),
        dict(k="step", theme="light", num="1", title="Cadastre-se", text="Crie sua conta e cadastre suas representadas, com a comissão, o prazo e as condições de cada fábrica.", tip="Leva poucos minutos."),
        dict(k="step", theme="light", num="2", title="Traga suas planilhas", text="Importe a carteira de clientes e as tabelas de preço que você já usa. Nada de digitar tudo de novo.", tip="Excel e CSV."),
        dict(k="step", theme="light", num="3", title="Venda e acompanhe", text="Tire o pedido na visita, envie a confirmação para o cliente e para a fábrica e acompanhe faturamento e comissão.", tip="No celular e no computador."),
        dict(k="cta", theme="dark", title="Lançamento em [18 de dezembro]", sub="30 dias grátis, sem cartão. Faça o pré-cadastro e seja avisado primeiro.", cta="Pré-cadastro: link na bio"),
     ],
     legenda=f"""Do pedido na mesa do cliente à comissão na sua conta, em 3 passos. 👇

1⃣ Cadastre suas representadas, com comissão e prazo de cada fábrica
2⃣ Traga suas planilhas de clientes e tabelas de preço
3⃣ Venda e acompanhe faturamento e comissão

Sem curso, sem complicação: pronto para usar no primeiro dia.

🚀 Lançamento em 18 de dezembro, com 30 dias grátis e sem cartão. Pré-cadastro no link da bio.

{TAGS}"""),

dict(id="p04", data="2026-12-14", hora="12:00", fase="Contagem", formato="Post", tema="Preço de fundador (500 vagas)",
     slides=[dict(k="price", theme="light", eyebrow="Preço de fundador", title="Para os [500 primeiros] representantes",
                  old="R$ 99,90", new="R$ 69,90", per="/mês", lines=["Preço travado por 12 meses", "Ou R$ 699 no plano anual", "30 dias grátis, sem cartão", "Pix, boleto ou cartão"],
                  body="Quem faz o pré-cadastro é avisado primeiro quando as vagas abrirem.", cta="Pré-cadastro: link na bio")],
     legenda=f"""Preço de fundador para os 500 primeiros. 🔒

Plano Essencial do REP CONTROL TEX:
❌ R$ 99,90 por mês
✅ R$ 69,90 por mês, travado por 12 meses (ou R$ 699 no plano anual)

E você testa 30 dias grátis, sem cartão.

Quem está no pré-cadastro é avisado primeiro no dia 18/12. Link na bio.

{TAGS2}"""),

dict(id="p05", data="2026-12-16", hora="12:00", fase="Contagem", formato="Post", tema="Contagem: faltam 2 dias",
     slides=[dict(k="count", theme="dark", num="2", label="dias", title="para você [parar de controlar] a representação no caderno.", cta="Pré-cadastro: link na bio")],
     legenda=f"""Faltam 2 dias. ⏳

Na sexta, 18 de dezembro, o REP CONTROL TEX entra no ar. Pedidos, comissões, agenda e clientes num só lugar.

Ainda não fez o pré-cadastro? É no link da bio e leva 30 segundos.

{TAGS}"""),

dict(id="p06", data="2026-12-17", hora="18:00", fase="Contagem", formato="Post", tema="É amanhã",
     slides=[dict(k="hero", theme="light", eyebrow="Lançamento · 18/12", title="É [amanhã].", sub="Amanhã cedo o REP CONTROL TEX abre para todos os representantes têxteis. Fique de olho no link da bio.", cta="Ative as notificações")],
     legenda=f"""É amanhã! 🚀

Amanhã cedo o REP CONTROL TEX abre as portas. Os 500 primeiros garantem o preço de fundador: R$ 69,90 por mês, travado por 12 meses.

Ative as notificações do perfil para não perder.

{TAGS}"""),

# ───────── FASE 2 · LANÇAMENTO ─────────
dict(id="p07", data="2026-12-18", hora="09:00", fase="Lançamento", formato="Post", tema="LANÇAMENTO: está no ar",
     depende="O app precisa estar no ar e o link da bio apontando para o cadastro.",
     slides=[dict(k="launch", theme="dark", eyebrow="Chegou o dia", title="O REP CONTROL TEX [está no ar].", sub="Pedidos, comissões, agenda e clientes num só lugar. Comece hoje com 30 dias grátis, sem cartão.", cta="Comece agora: link na bio")],
     legenda=f"""Chegou o dia: o REP CONTROL TEX está no ar! 🚀

A gestão da sua representação, do pedido à comissão, no celular e no computador:
✅ Pedidos profissionais com confirmação para cliente e fábrica
✅ Comissões conferidas, com alerta de divergência
✅ Agenda que lembra por você
✅ Carteira de clientes com aviso de quem parou de comprar
✅ Financeiro e gastos de viagem

🎁 30 dias grátis, sem cartão.
🔒 Os 500 primeiros garantem R$ 69,90 por mês por 12 meses.

Comece agora pelo link da bio.

{TAGS}"""),

dict(id="p08", data="2026-12-21", hora="12:00", fase="Lançamento", formato="Carrossel", tema="Primeiro dia no app",
     slides=[
        dict(k="hero", theme="dark", eyebrow="Acabou de criar sua conta?", title="Faça isso no [primeiro dia]", sub="3 passos para o app já trabalhar por você. Arraste →", cta="Arraste para ver"),
        dict(k="step", theme="light", num="1", title="Cadastre a primeira representada", text="Informe a comissão e a forma de recebimento: na liquidez, no faturamento ou nos dois.", tip="Dá para ajustar em cada pedido."),
        dict(k="step", theme="light", num="2", title="Importe seus clientes", text="Traga a planilha da sua carteira. O app organiza e começa a acompanhar quem compra e quem sumiu.", tip="Excel e CSV."),
        dict(k="step", theme="light", num="3", title="Lance o próximo pedido", text="Monte o pedido com a tabela da fábrica e envie a confirmação para você, o cliente e a representada.", tip="Por e-mail e WhatsApp."),
        dict(k="cta", theme="dark", title="Ficou com [dúvida]?", sub="Chama a gente no direct. Respondemos de segunda a sexta.", cta="Mande um direct"),
     ],
     legenda=f"""Criou sua conta no REP CONTROL TEX? Faça isso no primeiro dia. 👇

1⃣ Cadastre a primeira representada, com comissão e forma de recebimento
2⃣ Importe a planilha da sua carteira de clientes
3⃣ Lance o próximo pedido e envie a confirmação para cliente e fábrica

Pronto: a partir daí o app acompanha suas comissões e avisa o que precisa de atenção.

Ainda não começou? 30 dias grátis, sem cartão. Link na bio.

{TAGS}"""),

dict(id="p09", data="2026-12-23", hora="12:00", fase="Lançamento", formato="Post", tema="Agenda que lembra por você",
     slides=[dict(k="card", theme="light", eyebrow="Agenda e alertas", title="O app [lembra] para você não esquecer.",
                  card=dict(title="Hoje", badge="3 alertas", rows=[
                      ("Retornar Malharia Vale Azul", "Pediu nova tabela na última visita", "10h", "neutral"),
                      ("Comissão Têxtil Serra Verde", "Vence em 3 dias", "R$ 2.960", "warn"),
                      ("Confecção Bela Trama", "Sem comprar há 62 dias", "Ligar", "bad")]),
                  body="Retornos, vencimentos e clientes parados [aparecem sozinhos] na sua tela.", cta="Teste grátis: link na bio", note="Valores ilustrativos")],
     legenda=f"""Quantos retornos você prometeu este mês e esqueceu? 😅

No REP CONTROL TEX, a agenda trabalha por você:
🔔 Retornos de visita na hora certa
🔔 Comissões perto do vencimento
🔔 Clientes que pararam de comprar

Tudo aparece sozinho na tela, no celular e no computador.

30 dias grátis, sem cartão. Link na bio.

{TAGS2}"""),

dict(id="p10", data="2026-12-24", hora="10:00", fase="Natal", formato="Post", tema="Feliz Natal",
     slides=[dict(k="natal", theme="dark", title="Feliz [Natal]", sub="Que a sua ceia seja de mesa cheia e a cabeça, tranquila. Obrigado a cada representante que caminhou com a gente em 2026.", sign="Equipe REP CONTROL TEX")],
     legenda=f"""Feliz Natal! 🎄✨

A gente sabe quanta estrada, visita e pedido existe por trás de cada fim de ano de um representante.

Que esta noite seja de descanso, mesa cheia e gente querida por perto. Obrigado por caminhar com a gente em 2026.

Equipe REP CONTROL TEX

{TAGS_FEST}"""),

dict(id="p11", data="2026-12-28", hora="12:00", fase="Fim de ano", formato="Carrossel", tema="Checklist para fechar 2026",
     slides=[
        dict(k="hero", theme="dark", eyebrow="Antes de virar o ano", title="4 contas para [fechar 2026]", sub="Comece 2027 sabendo exatamente onde está. Arraste →", cta="Arraste para ver"),
        dict(k="step", theme="light", num="1", title="Comissões de dezembro", text="Confira o que já foi faturado, o que já caiu na conta e o que ainda falta receber de cada fábrica."),
        dict(k="step", theme="light", num="2", title="Clientes parados", text="Liste quem não comprou no segundo semestre. Eles são a sua primeira lista de ligações em janeiro."),
        dict(k="step", theme="light", num="3", title="Gastos de viagem", text="Some combustível, hotel e alimentação do ano. Você vai saber quanto custa atender cada região."),
        dict(k="step", theme="light", num="4", title="Meta de 2027", text="Defina a meta por representada, e não só um número geral. Fica mais fácil acompanhar mês a mês."),
        dict(k="cta", theme="dark", title="No app, essas contas [ficam prontas sozinhas].", sub="30 dias grátis, sem cartão.", cta="Teste grátis: link na bio"),
     ],
     legenda=f"""Antes de virar o ano, feche estas 4 contas. ✅

1⃣ Comissões de dezembro: o que foi faturado e o que falta receber
2⃣ Clientes parados: quem não comprou no segundo semestre
3⃣ Gastos de viagem: quanto custou atender cada região
4⃣ Meta de 2027 por representada

Salve este post para fazer o checklist.

No REP CONTROL TEX, essas contas ficam prontas sozinhas. 30 dias grátis, sem cartão. Link na bio.

{TAGS}"""),

dict(id="p12", data="2026-12-31", hora="10:00", fase="Ano Novo", formato="Post", tema="Feliz Ano Novo",
     slides=[dict(k="anonovo", theme="dark", title="Feliz [2027]", sub="Que o novo ano venha com pedido fechado, comissão conferida e rota bem planejada.", sign="Equipe REP CONTROL TEX")],
     legenda=f"""Feliz 2027! 🥂🎆

Que o novo ano traga pedido fechado, comissão conferida, cliente fiel e rota bem planejada.

Obrigado por fazer parte do primeiro capítulo do REP CONTROL TEX. Em 2027 a gente segue junto, cuidando do resto para você vender.

Boas festas!

{TAGS_FEST}"""),

# ───────── FASE 3 · JANEIRO: RETOMADA E FUNCIONALIDADES ─────────
dict(id="p13", data="2027-01-04", hora="12:00", fase="Janeiro", formato="Post", tema="Metas de 2027",
     slides=[dict(k="card", theme="light", eyebrow="Metas e relatórios", title="2027 começou. Qual é a sua [meta]?",
                  card=dict(title="Metas de janeiro", badge="Por representada", bars=[
                      ("Têxtil Serra Verde", 72), ("Malharia Vale Azul", 45), ("Fios Catarinense", 88)]),
                  body="Defina a meta de cada fábrica e acompanhe [mês a mês], sem planilha.", cta="Teste grátis: link na bio", note="Valores ilustrativos")],
     legenda=f"""2027 começou. Qual é a sua meta? 🎯

Meta boa é meta por representada, acompanhada todo mês, e não um número solto no caderno.

No REP CONTROL TEX você define a meta de cada fábrica e vê, a qualquer momento, quanto falta para chegar lá.

Conta nos comentários: qual é a sua meta para este ano? 👇

30 dias grátis, sem cartão. Link na bio.

{TAGS2}"""),

dict(id="p14", data="2027-01-06", hora="12:00", fase="Janeiro", formato="Post", tema="Cliente que parou de comprar",
     slides=[dict(k="card", theme="dark", eyebrow="Carteira de clientes", title="Cliente parou de comprar. [Você percebeu?]",
                  card=dict(title="Sem comprar há mais de 60 dias", badge="3 clientes", rows=[
                      ("Confecção Bela Trama", "Último pedido em outubro", "62 dias", "bad"),
                      ("Moda Fio de Ouro", "Último pedido em setembro", "95 dias", "bad"),
                      ("Ateliê Ponto Firme", "Último pedido em outubro", "71 dias", "bad")]),
                  body="O app avisa antes que o cliente vire do concorrente.", cta="Teste grátis: link na bio", note="Nomes e valores ilustrativos")],
     legenda=f"""Cliente que parou de comprar não avisa. Ele só some. 👀

Quando você percebe, já está comprando de outro representante.

O REP CONTROL TEX acompanha a sua carteira e mostra quem está há muito tempo sem pedido, para você ligar antes que seja tarde.

Janeiro é o mês perfeito para recuperar esses clientes. Teste grátis por 30 dias: link na bio.

{TAGS2}"""),

dict(id="p15", data="2027-01-08", hora="12:00", fase="Janeiro", formato="Carrossel", tema="Pedido profissional em minutos",
     slides=[
        dict(k="hero", theme="dark", eyebrow="Pedidos profissionais", title="Do áudio no WhatsApp ao [pedido profissional]", sub="Veja como fica um pedido no REP CONTROL TEX. Arraste →", cta="Arraste para ver"),
        dict(k="step", theme="light", num="1", title="Escolha a representada", text="A tabela de preços, a comissão e as condições da fábrica já vêm preenchidas."),
        dict(k="step", theme="light", num="2", title="Monte na frente do cliente", text="Pelo celular, durante a visita. Unidade, peça, cone ou rolo: do jeito que o têxtil vende."),
        dict(k="step", theme="light", num="3", title="Confirmação para todos", text="Você, o cliente e a representada recebem a cópia do pedido por e-mail e WhatsApp."),
        dict(k="step", theme="light", num="4", title="Acompanhe até a comissão", text="Faturamento, entrega e comissão do pedido ficam ligados, sem precisar cobrar ninguém."),
        dict(k="cta", theme="dark", title="Chega de pedido [perdido] no WhatsApp.", sub="30 dias grátis, sem cartão.", cta="Teste grátis: link na bio"),
     ],
     legenda=f"""Pedido fechado por áudio no WhatsApp? Nunca mais. 🎙️❌

No REP CONTROL TEX:
1⃣ Você escolhe a representada e a tabela já vem pronta
2⃣ Monta o pedido no celular, na frente do cliente
3⃣ Cliente, fábrica e você recebem a confirmação por e-mail e WhatsApp
4⃣ Faturamento, entrega e comissão ficam ligados ao pedido

Profissional para o cliente, seguro para você.

30 dias grátis, sem cartão. Link na bio.

{TAGS}"""),

dict(id="p16", data="2027-01-11", hora="12:00", fase="Janeiro", formato="Post", tema="Gastos de viagem",
     slides=[dict(k="card", theme="light", eyebrow="Financeiro da representação", title="Gastos de viagem que [somem] no fim do mês?",
                  card=dict(title="Viagem Vale do Itajaí", badge="3 dias", rows=[
                      ("Combustível", "Curitiba – Blumenau, ida e volta", "R$ 412", "neutral"),
                      ("Hotel", "2 diárias", "R$ 380", "neutral"),
                      ("Alimentação", "6 refeições", "R$ 283", "neutral")], total=("Total da viagem", "R$ 1.075")),
                  body="Registre na hora e saiba quanto custa [cada região] e cada representada.", cta="Teste grátis: link na bio", note="Valores ilustrativos")],
     legenda=f"""Você sabe quanto gastou na estrada no ano passado? ⛽🏨🍽️

Nota no porta-luvas, conta de cabeça e, no fim do mês, o dinheiro sumiu.

No REP CONTROL TEX você registra cada gasto na hora, pelo celular, e vê quanto custa atender cada região e cada representada. Fica fácil saber se a viagem compensou.

30 dias grátis, sem cartão. Link na bio.

{TAGS2}"""),

dict(id="p17", data="2027-01-13", hora="12:00", fase="Janeiro", formato="Post", tema="Enquete: qual a maior dor?",
     slides=[dict(k="quiz", theme="dark", eyebrow="Responda nos comentários", title="O que mais [tira o seu sono] na representação?",
                  options=[("A", "Conferir comissão"), ("B", "Organizar pedidos"), ("C", "Cliente que some"), ("D", "Planejar a rota")], cta="Comente a letra 👇")],
     legenda=f"""Responda com a letra! 👇

O que mais tira o seu sono na representação?

A) Conferir comissão
B) Organizar pedidos
C) Cliente que some
D) Planejar a rota

A gente lê todos os comentários, e as respostas vão virar os próximos conteúdos aqui do perfil.

{TAGS2}"""),

dict(id="p18", data="2027-01-15", hora="12:00", fase="Janeiro", formato="Carrossel", tema="Planilha x REP CONTROL TEX",
     slides=[
        dict(k="hero", theme="dark", eyebrow="Compare", title="Planilha ou [REP CONTROL TEX]?", sub="A mesma rotina, com a conta fechando no fim do mês. Arraste →", cta="Arraste para ver"),
        dict(k="compare", theme="light", topic="Comissão", bad="Conta feita na mão, conferida quando dá tempo.", good="Conferida pedido por pedido, com alerta quando a fábrica paga a menos."),
        dict(k="compare", theme="light", topic="Pedido", bad="Foto do caderno ou áudio no WhatsApp.", good="Pedido profissional com cópia para cliente e fábrica."),
        dict(k="compare", theme="light", topic="Clientes", bad="Quem parou de comprar só aparece quando já é tarde.", good="Aviso automático de clientes parados."),
        dict(k="cta", theme="dark", title="Sua planilha [vem junto].", sub="Importe o que você já tem e teste 30 dias grátis, sem cartão.", cta="Teste grátis: link na bio"),
     ],
     legenda=f"""Planilha ou REP CONTROL TEX? Compare. 👇

📊 Comissão
Planilha: conta na mão, conferida quando dá tempo
App: conferida pedido por pedido, com alerta de divergência

📝 Pedido
Planilha: foto do caderno ou áudio no WhatsApp
App: pedido profissional com cópia para cliente e fábrica

👥 Clientes
Planilha: quem sumiu só aparece quando é tarde
App: aviso automático de clientes parados

E a boa notícia: sua planilha vem junto. Importe o que você já tem e teste 30 dias grátis. Link na bio.

{TAGS}"""),

dict(id="p19", data="2027-01-18", hora="12:00", fase="Janeiro", formato="Post", tema="Importação de planilhas",
     slides=[dict(k="card", theme="light", eyebrow="Importação fácil", title="Traga suas planilhas. [Nada de redigitar.]",
                  card=dict(title="Importação concluída", badge="Pronto", rows=[
                      ("clientes.xlsx", "Carteira de clientes", "342", "good"),
                      ("tabela-serra-verde.xlsx", "Tabela de preços", "1.280 itens", "good"),
                      ("pedidos-2026.csv", "Histórico de pedidos", "615", "good")]),
                  body="Seus clientes, tabelas e histórico [no app em minutos].", cta="Teste grátis: link na bio", note="Valores ilustrativos")],
     legenda=f"""Medo de começar do zero? Não precisa. 📂

No REP CONTROL TEX você importa as planilhas que já usa:
✅ Carteira de clientes
✅ Tabelas de preço das fábricas
✅ Histórico de pedidos

Em minutos está tudo organizado e pronto para usar.

30 dias grátis, sem cartão. Link na bio.

{TAGS2}"""),

dict(id="p20", data="2027-01-20", hora="12:00", fase="Janeiro", formato="Post", tema="No celular, na visita",
     slides=[dict(k="hero", theme="dark", eyebrow="No celular, na visita", title="Seu escritório [cabe no bolso].", sub="Pedido, tabela de preços, histórico do cliente e comissão: tudo na mão durante a visita. E no computador quando voltar.", cta="Teste grátis: link na bio")],
     legenda=f"""Seu escritório cabe no bolso. 📱

Na visita, você abre o REP CONTROL TEX e tem na mão:
✅ A tabela de preços atualizada de cada fábrica
✅ O histórico de compras do cliente
✅ O pedido pronto para enviar

Voltou para casa? Está tudo no computador também.

30 dias grátis, sem cartão. Link na bio.

{TAGS}"""),

dict(id="p21", data="2027-01-22", hora="12:00", fase="Janeiro", formato="Post", tema="Seguro e seu (dados e acessos)",
     slides=[dict(k="hero", theme="light", eyebrow="Seguro e seu", title="Sua carteira de clientes é [sua].", sub="Seus dados ficam protegidos e seguem a LGPD. Você decide o que cada preposto ou assistente pode ver, tela por tela.", cta="Saiba mais: link na bio")],
     legenda=f"""Sua carteira de clientes é o seu maior patrimônio. 🔐

No REP CONTROL TEX:
✅ Seus dados são seus e seguem a LGPD
✅ Você decide o que cada preposto ou assistente pode ver, tela por tela
✅ Acesso protegido, no celular e no computador

Cresça a equipe sem perder o controle.

Saiba mais no link da bio.

{TAGS2}"""),

dict(id="p22", data="2027-01-25", hora="12:00", fase="Janeiro", formato="Post", tema="Em breve: RotaSeller",
     slides=[dict(k="soon", theme="dark", eyebrow="Em breve no REP CONTROL TEX", name="RotaSeller", title="Diga a cidade e o bairro. [O RotaSeller monta o seu dia.]",
                  sub="Clientes possíveis no mapa, rota pronta e sugestões de hotel, posto e restaurante pelo caminho.", cta="Siga para saber primeiro")],
     legenda=f"""Vem aí: RotaSeller. 🗺️

Você informa a cidade e o bairro. O RotaSeller mostra no mapa as empresas que você pode visitar, monta a rota e ainda sugere hotel, posto e restaurante pelo caminho.

Rota da semana decidida no improviso? Está com os dias contados.

Siga o perfil e ative as notificações para saber primeiro.

{TAGS}"""),

dict(id="p23", data="2027-01-27", hora="12:00", fase="Janeiro", formato="Post", tema="Em breve: Assistente de Pedidos",
     slides=[dict(k="soon", theme="dark", eyebrow="Em breve no REP CONTROL TEX", name="Assistente de Pedidos", title="Saiu do cliente? Conte o que vendeu. [O pedido fica pronto.]",
                  sub="Você fala do seu jeito, a inteligência artificial monta o pedido e você só confere antes de enviar.", cta="Siga para saber primeiro")],
     legenda=f"""Vem aí: Assistente de Pedidos. 🤖

Saiu do cliente? É só contar o que vendeu, do seu jeito. A inteligência artificial monta o pedido com a tabela da fábrica e você só confere antes de enviar.

Menos tempo digitando, mais tempo vendendo.

Siga o perfil e ative as notificações para saber primeiro.

{TAGS}"""),

dict(id="p24", data="2027-01-29", hora="12:00", fase="Janeiro", formato="Post", tema="Lembrete: preço de fundador",
     slides=[dict(k="price", theme="dark", eyebrow="Preço de fundador", title="Ainda dá tempo de [travar o preço].",
                  old="R$ 99,90", new="R$ 69,90", per="/mês", lines=["Travado por 12 meses", "Para os 500 primeiros", "30 dias grátis, sem cartão"],
                  body="Confira se ainda há vagas no link da bio.", cta="Garanta o seu: link na bio")],
     legenda=f"""Lembrete: o preço de fundador é só para os 500 primeiros. ⏰

Plano Essencial por R$ 69,90 por mês (em vez de R$ 99,90), travado por 12 meses. E você ainda testa 30 dias grátis, sem cartão.

Confira se ainda há vagas no link da bio.

{TAGS2}"""),
]
