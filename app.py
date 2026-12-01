
import streamlit as st
from datetime import date, timedelta
from urllib.parse import quote
import re

# =========================================================
# CONFIGURAÇÕES
# =========================================================

st.set_page_config(
    page_title="Vida Saudável",
    page_icon="🌿",
    layout="wide"
)

NUMERO_WHATSAPP = "5511957285204"

# =========================================================
# IDENTIDADE VISUAL
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

.stApp {
    background: #F3F7FC;
}

.main .block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #174C7E;
    font-weight: 800;
}

p, label, li {
    font-size: 16px;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #DCEBFA, #EFF6FD);
    border: 1px solid #D4E5F5;
    padding: 34px;
    border-radius: 20px;
    margin-bottom: 25px;
}

.hero::after {
    content: "";
    position: absolute;
    right: -15px;
    bottom: -55px;
    width: 260px;
    height: 220px;
    background-image:
        url("https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=600");
    background-size: cover;
    background-position: center;
    opacity: 0.10;
    border-radius: 50%;
    pointer-events: none;
}

.hero h1 {
    color: #174C7E;
    font-size: 38px;
    margin-bottom: 5px;
}

.hero p {
    color: #42627D;
}

.card {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #DCE8F3;
    margin-bottom: 16px;
}

.metric-card {
    background: #FFFFFF;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #DCE8F3;
    text-align: center;
}

.section-note {
    color: #54718B;
    font-size: 14px;
}

.stButton > button {
    background-color: #17649B !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 800 !important;
    min-height: 44px;
}

.stButton > button:hover {
    background-color: #104C78 !important;
}

.stLinkButton > a {
    background-color: #168A48 !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 800 !important;
    min-height: 44px;
}

.stLinkButton > a:hover {
    background-color: #116B37 !important;
}

div[data-testid="stProgressBar"] > div > div {
    background-color: #2479B8;
}

.footer {
    text-align: center;
    color: #71869A;
    padding: 28px 0 10px 0;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# FUNÇÕES
# =========================================================

def criar_link_whatsapp(numero, mensagem):
    telefone = re.sub(r"\\D", "", numero)

    if not telefone.startswith("55"):
        telefone = "55" + telefone

    return f"https://wa.me/{telefone}?text={quote(mensagem)}"


def formatar_lista(lista):
    if not lista:
        return "Não informado"
    return ", ".join(lista)


def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo da faixa de referência"
    elif imc < 25:
        return "Faixa de referência considerada adequada"
    elif imc < 30:
        return "Acima da faixa de referência"
    else:
        return "IMC elevado"


# =========================================================
# CABEÇALHO
# =========================================================

st.markdown("""
<div class="hero">
    <h1>🌿 Vida Saudável</h1>
    <p><strong>Pequenas atitudes, grandes transformações.</strong></p>
    <p>
        Acompanhe seus hábitos, conheça seus indicadores
        e dê novos passos em direção ao seu bem-estar.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# PERFIL
# =========================================================

st.header("👤 Conhecendo você")

with st.form("formulario_perfil"):

    col1, col2 = st.columns(2)

    with col1:
        nome = st.text_input("Como podemos chamar você?")

        idade = st.number_input(
            "Idade",
            min_value=1,
            max_value=120,
            value=30
        )

        peso = st.number_input(
            "Peso atual (kg)",
            min_value=1.0,
            max_value=300.0,
            value=70.0,
            step=0.5
        )

    with col2:
        altura = st.number_input(
            "Altura (metros)",
            min_value=0.5,
            max_value=2.5,
            value=1.70,
            step=0.01,
            format="%.2f"
        )

        genero = st.selectbox(
            "Gênero",
            [
                "Prefiro não informar",
                "Feminino",
                "Masculino",
                "Outro"
            ]
        )

        objetivo = st.selectbox(
            "Qual é seu principal objetivo?",
            [
                "Melhorar minha saúde",
                "Emagrecimento",
                "Ganhar massa muscular",
                "Melhorar meu condicionamento",
                "Ter mais disposição",
                "Criar hábitos saudáveis"
            ]
        )

    st.divider()

    st.subheader("🏃 Rotina de exercícios")

    atividades = [
        "Caminhada",
        "Musculação",
        "Corrida",
        "Ciclismo",
        "Natação",
        "Pilates",
        "Hidroginástica",
        "Exercícios em casa",
        "CrossFit",
        "Dança",
        "Esportes coletivos",
        "Yoga",
        "Outro"
    ]

    pratica_exercicios = st.checkbox(
        "Não pratico exercícios atualmente"
    )

    atividades_selecionadas = st.multiselect(
        "Quais atividades você pratica?",
        options=atividades,
        placeholder="Selecione uma ou mais atividades...",
        disabled=pratica_exercicios
    )

    st.caption(
        "Você pode selecionar várias atividades. "
        "Por exemplo: musculação e caminhada."
    )

    st.divider()

    st.subheader("🪑 Rotina diária")

    sedentarismo = st.selectbox(
        "Quanto tempo você costuma ficar sentado por dia?",
        [
            "Menos de 4 horas",
            "Entre 4 e 6 horas",
            "Entre 6 e 8 horas",
            "Mais de 8 horas"
        ]
    )

    sono = st.selectbox(
        "Quantas horas costuma dormir por noite?",
        [
            "Menos de 5 horas",
            "Entre 5 e 6 horas",
            "Entre 7 e 8 horas",
            "Mais de 8 horas"
        ]
    )

    st.divider()

    st.subheader("🥗 Hábitos e bem-estar")

    hidratacao = st.select_slider(
        "Como você avalia sua hidratação?",
        options=[
            "Muito baixa",
            "Baixa",
            "Regular",
            "Boa",
            "Excelente"
        ]
    )

    alimentacao = st.select_slider(
        "Como você avalia sua alimentação?",
        options=[
            "Muito ruim",
            "Ruim",
            "Regular",
            "Boa",
            "Excelente"
        ]
    )

    pausas = st.radio(
        "Você costuma fazer pausas para se movimentar durante o dia?",
        ["Sim", "Às vezes", "Não"],
        horizontal=True
    )

    st.divider()

    st.subheader("⚠️ Segurança")

    limitacoes = st.radio(
        "Você possui alguma limitação física, lesão ou restrição para exercícios?",
        ["Não", "Sim", "Prefiro não informar"],
        horizontal=True
    )

    sintomas = st.radio(
        "Você sente dor no peito, tontura intensa ou falta de ar incomum durante esforços?",
        ["Não", "Sim", "Prefiro não informar"],
        horizontal=True
    )

    st.divider()

    consentimento = st.checkbox(
        "Entendo que as informações serão utilizadas para apresentar "
        "orientações gerais de hábitos saudáveis e que elas não substituem "
        "uma avaliação profissional."
    )

    enviar = st.form_submit_button(
        "Gerar minha avaliação",
        use_container_width=True
    )


# =========================================================
# PROCESSAMENTO DA AVALIAÇÃO
# =========================================================

if enviar:

    if pratica_exercicios and atividades_selecionadas:
        st.error(
            "Você marcou que não pratica exercícios e também selecionou "
            "atividades. Ajuste uma das opções para continuar."
        )

    elif not consentimento:
        st.warning(
            "Confirme a informação sobre o uso dos dados para gerar sua avaliação."
        )

    else:

        if pratica_exercicios:
            atividades_finais = ["Não pratico exercícios"]
        else:
            atividades_finais = atividades_selecionadas

        st.session_state["perfil"] = {
            "nome": nome.strip(),
            "idade": idade,
            "peso": peso,
            "altura": altura,
            "genero": genero,
            "objetivo": objetivo,
            "atividades": atividades_finais,
            "sedentarismo": sedentarismo,
            "sono": sono,
            "hidratacao": hidratacao,
            "alimentacao": alimentacao,
            "pausas": pausas,
            "limitacoes": limitacoes,
            "sintomas": sintomas
        }

        st.session_state["avaliacao_gerada"] = True


# =========================================================
# RESULTADOS
# =========================================================

if st.session_state.get("avaliacao_gerada", False):

    perfil = st.session_state["perfil"]

    nome_exibicao = perfil["nome"] or "Visitante"
    idade = perfil["idade"]
    peso = perfil["peso"]
    altura = perfil["altura"]
    objetivo = perfil["objetivo"]
    atividades = perfil["atividades"]

    imc = calcular_imc(peso, altura)

    st.divider()
    st.header(f"📊 Sua avaliação, {nome_exibicao}!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Peso atual", f"{peso:.1f} kg")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Altura", f"{altura:.2f} m")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("IMC", f"{imc:.1f}")
        st.markdown('</div>', unsafe_allow_html=True)

    if idade >= 20:

        classificacao = classificar_imc(imc)

        st.info(
            f"Classificação pelo IMC: **{classificacao}**. "
            "O IMC é um indicador inicial e não avalia diretamente "
            "a composição corporal."
        )

        # =================================================
        # FAIXA DE PESO DE REFERÊNCIA
        # =================================================

        st.divider()
        st.header("⚖️ Sua faixa de peso de referência")

        peso_minimo = 18.5 * (altura ** 2)
        peso_maximo = 24.9 * (altura ** 2)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric(
                "Limite inferior da faixa",
                f"{peso_minimo:.1f} kg"
            )
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric(
                "Limite superior da faixa",
                f"{peso_maximo:.1f} kg"
            )
            st.markdown('</div>', unsafe_allow_html=True)

        st.success(
            f"Para sua altura, a faixa de referência pelo IMC adulto "
            f"é de **{peso_minimo:.1f} kg a {peso_maximo:.1f} kg**."
        )

        if peso > peso_maximo:
            diferenca = peso - peso_maximo

            st.write(
                f"Seu peso atual está **{diferenca:.1f} kg acima "
                "do limite superior dessa faixa de referência**."
            )

        elif peso < peso_minimo:
            diferenca = peso_minimo - peso

            st.write(
                f"Seu peso atual está **{diferenca:.1f} kg abaixo "
                "do limite inferior dessa faixa de referência**."
            )

        else:
            st.write(
                "Seu peso atual está dentro dessa faixa de referência."
            )

        st.caption(
            "A faixa não representa um peso ideal individual nem uma meta "
            "obrigatória. A avaliação profissional deve considerar composição "
            "corporal, histórico, idade e condições de saúde."
        )

    else:

        st.warning(
            "Para menores de 20 anos, não utilizamos a faixa adulta de IMC "
            "como referência. A interpretação deve considerar curvas "
            "específicas de crescimento."
        )

    # =====================================================
    # HIDRATAÇÃO
    # =====================================================

    st.divider()
    st.header("💧 Sua hidratação")

    if idade >= 20 and imc < 30:

        agua_min = peso * 30 / 1000
        agua_max = peso * 35 / 1000

        st.success(
            f"Como referência educativa, uma estimativa geral seria de "
            f"**{agua_min:.1f} a {agua_max:.1f} litros por dia**."
        )

        st.caption(
            "Estimativa simplificada de 30 a 35 ml por kg de peso. "
            "Não é uma prescrição individual. Clima, atividade física, "
            "alimentação e condições de saúde alteram as necessidades."
        )

    elif idade >= 20:

        st.warning(
            "Não vamos calcular automaticamente sua necessidade de água "
            "com base no peso, pois essa fórmula pode superestimar a "
            "quantidade necessária em algumas situações."
        )

    else:

        st.info(
            "Para menores de 20 anos, a necessidade de líquidos deve "
            "ser avaliada individualmente."
        )

    st.subheader("Registre seus copos de água")

    copos = st.select_slider(
        "Quantos copos de 250 ml você tomou hoje?",
        options=list(range(21)),
        value=0,
        key="copos_agua"
    )

    litros_registrados = copos * 0.25

    st.metric(
        "Água registrada hoje",
        f"{litros_registrados:.2f} litros"
    )

    st.caption(
        "Este registro considera os copos informados. Outras bebidas "
        "e a água presente nos alimentos também contribuem para a "
        "ingestão total de líquidos."
    )

    # =====================================================
    # ATIVIDADE FÍSICA
    # =====================================================

    st.divider()
    st.header("🚶 Movimento e atividade física")

    risco = (
        perfil["limitacoes"] != "Não"
        or perfil["sintomas"] != "Não"
    )

    if risco:

        st.warning(
            "Você informou uma limitação, restrição ou sintoma durante "
            "esforços. Por segurança, não vamos sugerir uma duração de "
            "exercício. Procure avaliação de um profissional de saúde "
            "antes de iniciar ou modificar atividades físicas. Se houver "
            "dor no peito, falta de ar intensa ou tontura importante, "
            "interrompa o esforço e procure atendimento."
        )

    elif atividades == ["Não pratico exercícios"]:

        st.info(
            "Uma boa forma de começar é inserir pequenos períodos de "
            "movimento na rotina, respeitando seu condicionamento e "
            "começando gradualmente."
        )

    elif not atividades:

        st.info(
            "Você ainda não informou atividades físicas. Experimente "
            "conversar com um profissional para encontrar uma atividade "
            "adequada aos seus objetivos."
        )

    else:

        st.success(
            "Você informou as seguintes atividades: "
            f"**{formatar_lista(atividades)}**."
        )

        st.write(
            "Mantenha uma rotina equilibrada, respeite os períodos "
            "de recuperação e procure orientação profissional para "
            "ajustar frequência e intensidade."
        )

    # =====================================================
    # ALIMENTAÇÃO
    # =====================================================

    st.divider()
    st.header("🥗 Alimentação saudável")

    st.markdown("""
    <div class="card">
        <h3>🥦 Verduras e legumes</h3>
        <p>Brócolis, cenoura, abobrinha, couve e alface.</p>
    </div>

    <div class="card">
        <h3>🍎 Frutas</h3>
        <p>Banana, maçã, laranja, mamão e frutas da estação.</p>
    </div>

    <div class="card">
        <h3>🍚 Cereais e tubérculos</h3>
        <p>Arroz, aveia, batata, mandioca e milho.</p>
    </div>

    <div class="card">
        <h3>🥚 Proteínas</h3>
        <p>Ovos, feijão, lentilha, peixe e carnes.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Prefira alimentos variados e minimamente processados. "
        "As quantidades e escolhas devem considerar suas necessidades individuais."
    )

    # =====================================================
    # ACOMPANHAMENTO SEMANAL
    # =====================================================

    st.divider()
    st.header("📅 Meu acompanhamento semanal")

    hoje = date.today()
    inicio_semana = hoje - timedelta(days=hoje.weekday())

    if (
        "semana_atual" not in st.session_state
        or st.session_state["semana_atual"] != str(inicio_semana)
    ):
        st.session_state["semana_atual"] = str(inicio_semana)
        st.session_state["habitos_semana"] = {}

    habitos = [
        "Bebi água ao longo do dia",
        "Comi frutas ou verduras",
        "Pratiquei alguma atividade física",
        "Fiz pausas para me movimentar",
        "Tive uma boa rotina de sono"
    ]

    dias = [
        "Segunda-feira",
        "Terça-feira",
        "Quarta-feira",
        "Quinta-feira",
        "Sexta-feira",
        "Sábado",
        "Domingo"
    ]

    dia_selecionado = st.selectbox(
        "Selecione o dia para registrar:",
        dias,
        index=hoje.weekday()
    )

    registros = st.session_state["habitos_semana"]

    st.subheader(dia_selecionado)

    for habito in habitos:

        chave = f"{inicio_semana}_{dia_selecionado}_{habito}"

        valor_atual = registros.get(chave, False)

        registros[chave] = st.checkbox(
            habito,
            value=valor_atual,
            key=chave
        )

    realizados = sum(
        1 for habito in habitos
        if registros.get(
            f"{inicio_semana}_{dia_selecionado}_{habito}",
            False
        )
    )

    percentual = realizados / len(habitos)

    st.progress(percentual)

    st.write(
        f"**{realizados} de {len(habitos)} hábitos realizados "
        f"({percentual * 100:.0f}%).**"
    )

    st.caption(
        "Os registros ficam temporariamente na sessão e podem ser "
        "perdidos ao encerrar a sessão ou acessar de outro dispositivo."
    )

    # =====================================================
    # PRÉ-AVALIAÇÃO PARA WHATSAPP
    # =====================================================

    st.divider()
    st.header("🤝 Encontre seu profissional")

    st.write(
        "Quer dar o próximo passo? Entre em contato para saber "
        "mais sobre acompanhamento nutricional ou físico."
    )

    st.markdown("""
    <div class="card">
        <h3>📋 Sua pré-avaliação</h3>
        <p>Os dados abaixo poderão acompanhar sua mensagem de contato.</p>
    </div>
    """, unsafe_allow_html=True)

    dados_preavaliacao = [
        f"Nome: {nome_exibicao}",
        f"Idade: {idade} anos",
        f"Peso atual: {peso:.1f} kg",
        f"Altura: {altura:.2f} m",
        f"IMC: {imc:.1f}",
        f"Objetivo: {objetivo}",
        f"Atividades: {formatar_lista(atividades)}",
        f"Tempo sentado: {perfil['sedentarismo']}",
        f"Sono: {perfil['sono']}",
        f"Avaliação da hidratação: {perfil['hidratacao']}",
        f"Avaliação da alimentação: {perfil['alimentacao']}",
        f"Pausas para movimentação: {perfil['pausas']}"
    ]

    if idade >= 20:
        dados_preavaliacao.append(
            f"Faixa de peso de referência pelo IMC: "
            f"{peso_minimo:.1f} a {peso_maximo:.1f} kg"
        )

    texto_preavaliacao = "\n".join(
        f"- {item}" for item in dados_preavaliacao
    )

    mensagem_base = (
        "Olá! Conheci o Vida Saudável e gostaria de informações "
        "sobre acompanhamento profissional.\n\n"
        "Minha pré-avaliação:\n"
        f"{texto_preavaliacao}\n\n"
    )

    mensagem_nutricional = (
        mensagem_base
        + "Tenho interesse em acompanhamento nutricional. "
        "Gostaria de saber como funciona."
    )

    mensagem_fisica = (
        mensagem_base
        + "Tenho interesse em acompanhamento físico e orientação "
        "de exercícios. Gostaria de saber como funciona."
    )

    link_nutricional = criar_link_whatsapp(
        NUMERO_WHATSAPP,
        mensagem_nutricional
    )

    link_fisico = criar_link_whatsapp(
        NUMERO_WHATSAPP,
        mensagem_fisica
    )

    st.info(
        "Antes de abrir o WhatsApp, você poderá autorizar o compartilhamento "
        "dos dados desta pré-avaliação. Informações sobre limitações físicas "
        "e sintomas não serão incluídas."
    )

    autoriza_compartilhamento = st.checkbox(
        "Autorizo o compartilhamento dos dados da pré-avaliação exibidos "
        "acima com o contato responsável pelo atendimento via WhatsApp."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="card">
            <h3>🥗 Acompanhamento nutricional</h3>
            <p>Converse sobre alimentação, hábitos e orientação nutricional.</p>
        </div>
        """, unsafe_allow_html=True)

        st.link_button(
            "WhatsApp — Nutrição",
            link_nutricional,
            use_container_width=True,
            disabled=not autoriza_compartilhamento
        )

    with col2:

        st.markdown("""
        <div class="card">
            <h3>🏋️ Acompanhamento físico</h3>
            <p>Converse sobre condicionamento e orientação de exercícios.</p>
        </div>
        """, unsafe_allow_html=True)

        st.link_button(
            "WhatsApp — Atividade física",
            link_fisico,
            use_container_width=True,
            disabled=not autoriza_compartilhamento
        )

    if not autoriza_compartilhamento:
        st.caption(
            "Marque a autorização acima para habilitar os botões de contato."
        )

    st.caption(
        "A mensagem será aberta com os dados preenchidos, mas só será "
        "enviada quando a pessoa confirmar o envio no WhatsApp."
    )


# =========================================================
# RODAPÉ
# =========================================================

st.markdown("""
<div class="footer">
    🌿 Vida Saudável • Versão 2.4<br>
    Seu bem-estar começa com pequenas escolhas.
</div>
""", unsafe_allow_html=True)
