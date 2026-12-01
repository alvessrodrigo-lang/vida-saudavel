import streamlit as st
from datetime import date, timedelta
import math

st.set_page_config(
    page_title="Vida Saudável | Seu ponto de partida",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==================================================
# VISUAL
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

.stApp {
    background: #F0F7F2;
    color: #243B30;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

h1 {
    font-size: 2.7rem !important;
    font-weight: 800 !important;
    color: #176B52;
}

h2 {
    font-size: 2rem !important;
    font-weight: 800 !important;
    color: #176B52;
}

h3 {
    font-size: 1.45rem !important;
    font-weight: 700 !important;
    color: #176B52;
}

p, label, .stMarkdown {
    font-size: 1.08rem;
}

.hero {
    background: linear-gradient(120deg,#176B52,#39A477);
    padding: 2.5rem;
    border-radius: 24px;
    color: white;
    margin-bottom: 1.5rem;
}

.hero h1 {
    color: white !important;
    font-size: 2.8rem !important;
}

.hero p {
    color: #E8F5ED;
    font-size: 1.2rem;
}

.card {
    background: white;
    border: 1px solid #DCE9E1;
    border-radius: 18px;
    padding: 1.4rem;
    margin: .6rem 0;
}

.metric {
    background: white;
    border: 1px solid #DCE9E1;
    border-radius: 18px;
    padding: 1.2rem;
}

.muted {
    color: #52665D;
    font-size: 1rem;
}

.stButton > button[kind="primary"] {
    background: #176B52;
    color: white;
    border-radius: 12px;
    font-size: 1.1rem;
    font-weight: 700;
    padding: .65rem 1rem;
}

.stButton > button[kind="primary"]:hover {
    background: #218563;
    border-color: #218563;
}

.stProgress > div > div > div > div {
    background-color: #39A477;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# CABEÇALHO
# ==================================================

st.markdown("""
<div class="hero">
<h1>🌿 Vida Saudável</h1>
<p>Sua saúde começa com pequenas mudanças.</p>
<p>Conheça seus hábitos, estabeleça metas e acompanhe sua evolução.</p>
</div>
""", unsafe_allow_html=True)

st.info(
    "Ferramenta educativa de bem-estar. Não realiza diagnósticos "
    "nem substitui orientação profissional."
)


# ==================================================
# FORMULÁRIO
# ==================================================

with st.form("perfil_form"):

    st.subheader("1. Sobre você")

    c1, c2 = st.columns(2)

    with c1:
        nome = st.text_input("Nome", max_chars=50)

        idade = st.number_input(
            "Idade",
            min_value=5,
            max_value=110,
            value=30
        )

        peso = st.number_input(
            "Peso (kg)",
            min_value=10.0,
            max_value=350.0,
            value=70.0,
            step=0.5
        )

    with c2:

        genero = st.selectbox(
            "Gênero (opcional)",
            [
                "Prefiro não informar",
                "Feminino",
                "Masculino",
                "Outro"
            ]
        )

        altura = st.number_input(
            "Altura (cm)",
            min_value=80,
            max_value=230,
            value=170
        )

        objetivo = st.selectbox(
            "Objetivo principal",
            [
                "Melhorar o condicionamento",
                "Criar rotina mais ativa",
                "Melhorar a disposição",
                "Cuidar do bem-estar",
                "Ficar Monstrão"
            ]
        )

    st.divider()
    st.subheader("2. Movimento")

    atividade = st.radio(
        "Você pratica exercícios?",
        [
            "Não pratico",
            "Ocasionalmente",
            "1 a 2 vezes por semana",
            "3 ou mais vezes por semana"
        ]
    )

    tipo = st.multiselect(
        "Atividades praticadas",
        [
            "Caminhada",
            "Corrida",
            "Musculação",
            "Bicicleta",
            "Natação",
            "Esportes",
            "Dança",
            "Exercícios em casa",
            "Pilates",
            "Hidroginástica",
            "CrossFit"
        ]
    )

    sentado = st.selectbox(
        "Tempo sentado por dia",
        [
            "Menos de 4 horas",
            "De 4 a 6 horas",
            "De 6 a 8 horas",
            "Mais de 8 horas",
            "Não sei"
        ]
    )

    st.divider()
    st.subheader("3. Hábitos")

    sono = st.selectbox(
        "Horas de sono",
        [
            "Menos de 5 horas",
            "5 a 6 horas",
            "7 a 9 horas",
            "Mais de 9 horas",
            "Varia bastante"
        ]
    )

    agua = st.selectbox(
        "Como avalia sua hidratação?",
        [
            "Bebo pouca água",
            "Poderia melhorar",
            "Costumo me hidratar",
            "Não sei"
        ]
    )

    alimentacao = st.selectbox(
        "Como avalia sua alimentação?",
        [
            "Poderia melhorar",
            "Razoavelmente equilibrada",
            "Variada e equilibrada",
            "Prefiro não responder"
        ]
    )

    pausas = st.selectbox(
        "Faz pausas para se movimentar?",
        [
            "Quase nunca",
            "Às vezes",
            "Frequentemente"
        ]
    )

    st.divider()
    st.subheader("4. Segurança")

    limitacao = st.radio(
        "Possui lesão, limitação ou orientação para evitar movimentos?",
        [
            "Não",
            "Sim",
            "Não tenho certeza"
        ]
    )

    sintomas = st.multiselect(
        "Apresenta algum sintoma durante esforço?",
        [
            "Dor ou pressão no peito",
            "Desmaio ou tontura intensa",
            "Falta de ar fora do habitual",
            "Palpitações com mal-estar",
            "Nenhum desses"
        ]
    )

    consentimento = st.checkbox(
        "Entendi que estas informações são educativas."
    )

    enviado = st.form_submit_button(
        "Ver minhas sugestões",
        type="primary",
        use_container_width=True
    )


# ==================================================
# PROCESSAMENTO DO FORMULÁRIO
# ==================================================

if enviado:

    if not nome.strip():

        st.error("Informe seu nome.")

    elif not consentimento:

        st.error("Confirme a leitura do aviso.")

    else:

        st.session_state["resultado"] = {
            "nome": nome.strip(),
            "idade": int(idade),
            "peso": peso,
            "altura": altura,
            "genero": genero,
            "objetivo": objetivo,
            "atividade": atividade,
            "tipo": tipo,
            "sentado": sentado,
            "sono": sono,
            "agua": agua,
            "alimentacao": alimentacao,
            "pausas": pausas,
            "limitacao": limitacao,
            "sintomas": sintomas
        }


# ==================================================
# RESULTADOS
# ==================================================

if "resultado" in st.session_state:

    r = st.session_state["resultado"]

    st.divider()

    st.header(f"Seu ponto de partida, {r['nome']} 🌱")


    # ==================================================
    # IMC
    # ==================================================

    st.subheader("📊 Seu indicador corporal")

    imc = r["peso"] / ((r["altura"] / 100) ** 2)

    agua_min = None
    agua_max = None

    if r["idade"] < 20:

        st.warning(
            "Para menores de 20 anos, o IMC precisa de interpretação "
            "por idade e sexo, utilizando curvas de crescimento. "
            "Procure orientação profissional."
        )

    else:

        if imc < 18.5:
            faixa = "Abaixo da faixa de referência"

        elif imc < 25:
            faixa = "Faixa de referência adequada"

        elif imc < 30:
            faixa = "Sobrepeso"

        elif imc < 35:
            faixa = "Obesidade classe I"

        elif imc < 40:
            faixa = "Obesidade classe II"

        else:
            faixa = "Obesidade classe III"

        a, b = st.columns(2)

        a.metric(
            "IMC",
            f"{imc:.1f} kg/m²"
        )

        b.metric(
            "Classificação",
            faixa
        )

        st.caption(
            "O IMC é um indicador de triagem, não um diagnóstico. "
            "A interpretação pode variar conforme idade e composição corporal."
        )


    # ==================================================
    # ESTIMATIVA DE HIDRATAÇÃO
    # ==================================================

    st.divider()

    st.header("💧 Sua estimativa de hidratação")

    if r["idade"] < 20:

        st.info(
            "Para menores de 20 anos, a necessidade de líquidos "
            "depende da idade, crescimento e outros fatores. "
            "Não aplicamos a fórmula de adultos."
        )

    elif imc >= 30:

        st.warning(
            "Como o IMC está na faixa de obesidade, calcular a "
            "hidratação diretamente pelo peso atual pode superestimar "
            "a necessidade. Por isso, não apresentamos uma meta "
            "automática em litros. Uma avaliação individualizada "
            "é mais adequada."
        )

    else:

        agua_min = r["peso"] * 30 / 1000
        agua_max = r["peso"] * 35 / 1000

        a, b = st.columns(2)

        a.metric(
            "Referência inferior",
            f"{agua_min:.2f} L"
        )

        b.metric(
            "Referência superior",
            f"{agua_max:.2f} L"
        )

        st.success(
            f"Para o peso informado de {r['peso']:.1f} kg, "
            f"a referência ilustrativa é de "
            f"{agua_min:.2f} a {agua_max:.2f} litros de líquidos por dia."
        )

    st.caption(
        "Estimativa educativa baseada em 30 a 35 ml por kg de peso, "
        "não uma meta universal. Essa referência considera líquidos "
        "totais, incluindo bebidas e água presente nos alimentos, "
        "e não apenas água pura. A necessidade varia conforme clima, "
        "atividade física, alimentação e condições de saúde. "
        "Pessoas com doenças renais, cardíacas ou restrição de líquidos "
        "devem seguir orientação profissional."
    )


    # ==================================================
    # CAMINHADA
    # ==================================================

    st.divider()

    st.header("🚶 Seu indicador de movimento")

    if r["atividade"] == "Não pratico":

        minutos = 5
        frequencia = "Em dias alternados, se confortável."

    elif r["atividade"] == "Ocasionalmente":

        minutos = 10
        frequencia = "Comece com 2 a 3 dias na semana."

    elif r["atividade"] == "1 a 2 vezes por semana":

        minutos = 15
        frequencia = "Mantenha uma rotina possível."

    else:

        minutos = 20
        frequencia = "Alterne atividades e recuperação."

    risco = (
        any(s != "Nenhum desses" for s in r["sintomas"])
        or r["limitacao"] != "Não"
    )

    if risco:

        st.warning(
            "Antes de seguir uma sugestão de caminhada, procure "
            "orientação profissional devido às respostas de segurança."
        )

    else:

        st.markdown(
            '<div class="card">',
            unsafe_allow_html=True
        )

        c1, c2 = st.columns([1, 2])

        with c1:

            st.markdown("## ⏱️")

            st.metric(
                "Sugestão inicial",
                f"{minutos} min"
            )

        with c2:

            st.write("**Caminhada em ritmo confortável**")
            st.write(frequencia)
            st.write("Aumente gradualmente, conforme sua adaptação.")

        st.markdown(
            '</div>',
            unsafe_allow_html=True
        )

    st.caption(
        "Esta é uma ideia inicial educativa, não uma prescrição. "
        "Interrompa a atividade diante de dor, tontura ou mal-estar."
    )


    # ==================================================
    # ACOMPANHAMENTO DE HIDRATAÇÃO
    # ==================================================

    st.divider()

    st.header("🚰 Meu consumo diário de água")

    st.write(
        "Registre quantos copos de água você consumiu hoje."
    )

    copos = st.select_slider(
        "Quantidade de copos de água consumidos",
        options=list(range(0, 21)),
        value=0,
        key="copos_agua"
    )

    litros_consumidos = copos * 0.25

    st.metric(
        "Água registrada hoje",
        f"{litros_consumidos:.2f} litros"
    )

    st.progress(
        copos / 20
    )

    st.caption(
        "Para este registro, consideramos copos de 250 ml. "
        "O acompanhamento é ilustrativo e não representa todo "
        "o consumo de líquidos do dia."
    )

    if agua_min is not None:

        st.write(
            f"Referência estimada de líquidos totais: "
            f"{agua_min:.2f} a {agua_max:.2f} litros."
        )

        st.info(
            "Compare os registros de água com a referência apenas "
            "como informação visual: bebidas e alimentos também "
            "contribuem para a ingestão total de líquidos."
        )


    # ==================================================
    # ALIMENTAÇÃO
    # ==================================================

    st.divider()

    st.header(
        "🥗 Conheça alimentos que ajudam a compor uma rotina variada"
    )

    alimentos = [
        (
            "🍎 Frutas",
            "Maçã, banana, laranja, mamão e outras frutas."
        ),
        (
            "🥦 Verduras e legumes",
            "Brócolis, cenoura, couve, abóbora e tomate."
        ),
        (
            "🌾 Grãos e cereais",
            "Arroz, aveia, milho e outros alimentos variados."
        ),
        (
            "🫘 Leguminosas",
            "Feijão, lentilha, ervilha e grão-de-bico."
        ),
        (
            "🥜 Oleaginosas",
            "Castanhas, amendoim e nozes."
        )
    ]

    colunas = st.columns(3)

    for i, (titulo, descricao) in enumerate(alimentos):

        with colunas[i % 3]:

            st.markdown(
                f'<div class="card"><h3>{titulo}</h3>'
                f'<p class="muted">{descricao}</p></div>',
                unsafe_allow_html=True
            )

    st.info(
        "Priorize alimentos in natura ou minimamente processados, "
        "variedade e preparações caseiras. Não é necessário excluir "
        "grupos alimentares ou adotar dietas restritivas."
    )


    # ==================================================
    # ACOMPANHAMENTO SEMANAL
    # ==================================================

    st.divider()

    st.header("📅 Meu acompanhamento semanal")

    st.write(
        "Marque os hábitos realizados. Seu progresso será calculado "
        "com base nas atividades registradas nesta semana."
    )

    inicio_semana = date.today() - timedelta(
        days=date.today().weekday()
    )

    dias = [
        "Segunda-feira",
        "Terça-feira",
        "Quarta-feira",
        "Quinta-feira",
        "Sexta-feira",
        "Sábado",
        "Domingo"
    ]

    habitos = [
        "Fiz uma caminhada ou atividade adequada",
        "Fiz pausas para me movimentar",
        "Mantive atenção à hidratação",
        "Incluí alimentos variados nas refeições",
        "Cuidei da minha rotina de sono"
    ]

    chave_semana = str(inicio_semana)

    if "semanas" not in st.session_state:

        st.session_state["semanas"] = {}

    if chave_semana not in st.session_state["semanas"]:

        st.session_state["semanas"][chave_semana] = {}

    registros = st.session_state["semanas"][chave_semana]

    dia_atual = date.today().weekday()

    dia_escolhido = st.selectbox(
        "Selecione o dia",
        options=list(range(7)),
        format_func=lambda x: dias[x],
        index=dia_atual
    )

    st.write(
        f"**Hábitos de {dias[dia_escolhido]}**"
    )

    for i, habito in enumerate(habitos):

        chave = f"{dia_escolhido}_{i}"

        valor = registros.get(chave, False)

        novo = st.checkbox(
            habito,
            value=valor,
            key=f"semana_{chave_semana}_{chave}"
        )

        registros[chave] = novo

    total = len(habitos) * 7

    concluidos = sum(registros.values())

    percentual = concluidos / total

    st.subheader("Resumo da semana")

    st.metric(
        "Hábitos registrados",
        f"{concluidos} de {total}"
    )

    st.progress(percentual)

    st.write(
        f"Progresso semanal: **{percentual * 100:.0f}%**"
    )

    st.caption(
        "O acompanhamento desta versão fica salvo somente "
        "durante a sessão ativa do aplicativo. Ainda não há "
        "armazenamento permanente entre sessões."
    )


    # ==================================================
    # ALERTAS DE SEGURANÇA
    # ==================================================

    sinais_alerta = any(
        s != "Nenhum desses" for s in r["sintomas"]
    )

    if sinais_alerta:

        st.error(
            "Você indicou sintomas que merecem atenção. Não inicie "
            "ou intensifique exercícios por conta própria. Procure "
            "avaliação de saúde. Em caso de dor no peito, desmaio "
            "ou falta de ar intensa ou súbita, procure urgência."
        )

    elif r["limitacao"] != "Não":

        st.warning(
            "Procure orientação profissional para adaptar atividades "
            "à sua condição."
        )


    # ==================================================
    # FINALIZAÇÃO
    # ==================================================

    st.divider()

    if st.button("Refazer avaliação"):

        del st.session_state["resultado"]

        st.rerun()

    st.caption(
        "Vida Saudável • Versão 2.2 • Informação educativa, "
        "não substitui atendimento profissional."
    )


else:

    st.markdown("---")

    st.caption(
        "Preencha sua avaliação para visualizar suas sugestões "
        "e seu acompanhamento."
    )

