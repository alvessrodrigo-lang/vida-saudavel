
import streamlit as st
from datetime import date, timedelta
from urllib.parse import quote
import re

# =====================================================
# CONFIGURAÇÕES
# =====================================================

st.set_page_config(
    page_title="Vida Saudável",
    page_icon="🌿",
    layout="wide"
)

# =====================================================
# IDENTIDADE VISUAL
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

.stApp {
    background-color: #f4f8f4;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

h1, h2, h3 {
    color: #245b3b;
    font-weight: 800;
}

p, label, li {
    font-size: 16px;
}

.card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e2eee4;
    margin-bottom: 18px;
}

.hero {
    background: linear-gradient(120deg, #dff1e2, #edf7ed);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    margin-bottom: 5px;
}

.stButton > button,
.stLinkButton > a {
    background-color: #27834b !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 700 !important;
    padding: 10px 18px !important;
}

.stButton > button:hover,
.stLinkButton > a:hover {
    background-color: #1c6638 !important;
}

.metric-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #e2eee4;
    text-align: center;
}

.footer {
    text-align: center;
    color: #718477;
    padding: 25px 0 10px 0;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# FUNÇÃO WHATSAPP
# =====================================================

def criar_link_whatsapp(numero, mensagem):
    telefone = re.sub(r"\D", "", numero)

    if not telefone.startswith("55"):
        telefone = "55" + telefone

    return f"https://wa.me/{telefone}?text={quote(mensagem)}"


NUMERO_WHATSAPP = "11957285204"

# =====================================================
# CABEÇALHO
# =====================================================

st.markdown("""
<div class="hero">
    <h1>🌿 Vida Saudável</h1>
    <p>Pequenas atitudes, grandes transformações.</p>
    <p>Cuide da sua alimentação, movimento, hidratação
    e bem-estar todos os dias.</p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# PERFIL E AVALIAÇÃO
# =====================================================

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
            step=0.01
        )

        genero = st.selectbox(
            "Gênero",
            ["Prefiro não informar", "Feminino", "Masculino", "Outro"]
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

    st.subheader("🏃 Rotina e atividade física")

    atividade = st.selectbox(
        "Como é sua rotina de exercícios?",
        [
            "Não pratico exercícios",
            "Caminhada",
            "Musculação",
            "Corrida",
            "Exercícios em casa",
            "Pilates",
            "Hidroginástica",
            "CrossFit",
            "Outro"
        ]
    )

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
        options=["Muito baixa", "Baixa", "Regular", "Boa", "Excelente"]
    )

    alimentacao = st.select_slider(
        "Como você avalia sua alimentação?",
        options=["Muito ruim", "Ruim", "Regular", "Boa", "Excelente"]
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

    consentimento = st.checkbox(
        "Entendo que as informações fornecidas serão utilizadas para apresentar "
        "orientações gerais de hábitos saudáveis e não substituem avaliação profissional."
    )

    enviar = st.form_submit_button(
        "Gerar minha avaliação",
        use_container_width=True
    )

# =====================================================
# RESULTADOS
# =====================================================

if enviar:

    if not consentimento:
        st.warning("Para continuar, confirme que compreendeu as orientações acima.")

    else:
        st.session_state["perfil"] = {
            "nome": nome,
            "idade": idade,
            "peso": peso,
            "altura": altura,
            "objetivo": objetivo,
            "atividade": atividade,
            "limitacoes": limitacoes,
            "sintomas": sintomas
        }

        st.session_state["avaliacao_gerada"] = True

if st.session_state.get("avaliacao_gerada", False):

    perfil = st.session_state["perfil"]

    nome_exibicao = perfil["nome"].strip() or "Visitante"
    idade = perfil["idade"]
    peso = perfil["peso"]
    altura = perfil["altura"]
    objetivo = perfil["objetivo"]
    atividade = perfil["atividade"]
    limitacoes = perfil["limitacoes"]
    sintomas = perfil["sintomas"]

    imc = peso / (altura ** 2)

    st.divider()
    st.header(f"📊 Sua avaliação, {nome_exibicao}!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Seu peso", f"{peso:.1f} kg")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Sua altura", f"{altura:.2f} m")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("IMC", f"{imc:.1f}")
        st.markdown('</div>', unsafe_allow_html=True)

    if idade >= 20:
        if imc < 18.5:
            classificacao = "Abaixo da faixa de referência"
        elif imc < 25:
            classificacao = "Faixa de referência considerada adequada"
        elif imc < 30:
            classificacao = "Acima da faixa de referência"
        else:
            classificacao = "IMC elevado"

        st.info(
            f"Classificação pelo IMC: **{classificacao}**. "
            "O IMC é apenas um indicador inicial e não avalia composição corporal."
        )
    else:
        st.info(
            "Para pessoas menores de 20 anos, a interpretação do IMC "
            "deve considerar idade e sexo em curvas específicas de crescimento."
        )

    # =================================================
    # HIDRATAÇÃO
    # =================================================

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
            "Estimativa simplificada baseada no peso corporal (30–35 ml/kg). "
            "Não é uma prescrição individual. Necessidades variam conforme "
            "clima, atividade, alimentação e condições de saúde."
        )

    elif idade >= 20:
        st.warning(
            "Não vamos calcular automaticamente sua necessidade de água "
            "com base no peso. Em algumas situações, essa fórmula pode "
            "superestimar a quantidade necessária."
        )

    else:
        st.info(
            "Para menores de 20 anos, a necessidade de líquidos deve ser "
            "avaliada de acordo com a idade e outras características individuais."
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
        "Este registro considera apenas os copos informados. "
        "Outras bebidas e a água presente nos alimentos também contribuem "
        "para a ingestão total de líquidos."
    )

    # =================================================
    # CAMINHADA
    # =================================================

    st.divider()
    st.header("🚶 Movimento e caminhada")

    risco = (
        limitacoes != "Não" or sintomas != "Não"
    )

    if risco:
        st.warning(
            "Você informou uma limitação, restrição ou sintoma durante esforços. "
            "Por segurança, não vamos sugerir uma duração de caminhada. "
            "Procure avaliação de um profissional de saúde antes de iniciar "
            "ou modificar atividades físicas. Se houver dor no peito, falta "
            "de ar intensa ou tontura importante, interrompa o esforço e "
            "procure atendimento."
        )

    else:
        if atividade == "Não pratico exercícios":
            minutos = 5
            mensagem = "Comece gradualmente, respeitando seus limites."
        elif atividade == "Caminhada":
            minutos = 15
            mensagem = "Mantenha uma rotina confortável e progressiva."
        elif atividade in ["Musculação", "Corrida", "CrossFit"]:
            minutos = 20
            mensagem = "Combine sua rotina com recuperação adequada."
        else:
            minutos = 10
            mensagem = "Movimente-se de forma confortável e progressiva."

        st.success(
            f"Uma sugestão inicial educativa é reservar cerca de "
            f"**{minutos} minutos** para uma caminhada leve, se você se "
            "sentir bem e não tiver contraindicações."
        )

        st.caption(mensagem)

    st.caption(
        "A recomendação de atividade física deve ser individualizada. "
        "Não é necessário começar com intensidade elevada."
    )

    # =================================================
    # ALIMENTAÇÃO
    # =================================================

    st.divider()
    st.header("🥗 Alimentação saudável")

    st.write(
        "Uma alimentação equilibrada pode incluir diferentes grupos de alimentos:"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>🥦 Verduras e legumes</h3>
        <p>Brócolis, cenoura, abobrinha, couve e alface.</p>
        </div>
        <div class="card">
        <h3>🍎 Frutas</h3>
        <p>Banana, maçã, laranja, mamão e outras frutas da estação.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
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

    # =================================================
    # ACOMPANHAMENTO SEMANAL
    # =================================================

    st.divider()
    st.header("📅 Meu acompanhamento semanal")

    st.write(
        "Marque os hábitos que conseguiu realizar. "
        "O acompanhamento é reiniciado conforme a semana muda."
    )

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

    st.subheader(dia_selecionado)

    if "habitos_semana" not in st.session_state:
        st.session_state["habitos_semana"] = {}

    registros = st.session_state["habitos_semana"]

    for habito in habitos:
        chave = f"{inicio_semana}_{dia_selecionado}_{habito}"

        valor_atual = registros.get(chave, False)

        registros[chave] = st.checkbox(
            habito,
            value=valor_atual,
            key=chave
        )

    total_habitos = len(habitos)
    realizados = sum(
        1 for habito in habitos
        if registros.get(
            f"{inicio_semana}_{dia_selecionado}_{habito}",
            False
        )
    )

    percentual = realizados / total_habitos

    st.progress(percentual)

    st.write(
        f"**{realizados} de {total_habitos} hábitos realizados "
        f"({percentual * 100:.0f}%).**"
    )

    st.caption(
        "Os registros ficam temporariamente na sessão do navegador "
        "e podem ser perdidos ao encerrar a sessão ou acessar de outro dispositivo."
    )

# =====================================================
# ENCONTRE SEU PROFISSIONAL
# =====================================================

st.divider()

st.header("🤝 Encontre seu profissional")

st.write(
    "Quer dar um próximo passo na sua jornada? "
    "Entre em contato para saber mais sobre acompanhamento profissional."
)

col1, col2 = st.columns(2)

mensagem_nutri = (
    "Olá! Conheci o Vida Saudável e gostaria de saber mais "
    "sobre acompanhamento nutricional."
)

mensagem_professor = (
    "Olá! Conheci o Vida Saudável e gostaria de saber mais "
    "sobre acompanhamento físico e orientação de exercícios."
)

link_nutri = criar_link_whatsapp(
    NUMERO_WHATSAPP,
    mensagem_nutri
)

link_professor = criar_link_whatsapp(
    NUMERO_WHATSAPP,
    mensagem_professor
)

with col1:
    st.markdown("""
    <div class="card">
        <h3>🥗 Acompanhamento nutricional</h3>
        <p>Tem interesse em melhorar sua alimentação?
        Entre em contato para conversar sobre acompanhamento nutricional.</p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Conversar sobre nutrição pelo WhatsApp",
        link_nutri,
        use_container_width=True
    )

with col2:
    st.markdown("""
    <div class="card">
        <h3>🏋️ Acompanhamento físico</h3>
        <p>Quer melhorar seu condicionamento e ter orientação
        para seus exercícios? Entre em contato.</p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Conversar sobre atividade física pelo WhatsApp",
        link_professor,
        use_container_width=True
    )

st.caption(
    "O Vida Saudável oferece informações educativas. "
    "Acompanhamentos nutricionais e físicos devem ser realizados "
    "por profissionais habilitados."
)

# =====================================================
# RODAPÉ
# =====================================================

st.markdown("""
<div class="footer">
    🌿 Vida Saudável • Versão 2.3<br>
    Seu bem-estar começa com pequenas escolhas.
</div>
""", unsafe_allow_html=True)
