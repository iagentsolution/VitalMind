import streamlit as st
from groq import Groq
from datetime import date

# 1. CONFIGURACIÓN E IDENTIDAD VISUAL (LIMPIA Y MINIMALISTA)
st.set_page_config(page_title="VitalMind", page_icon="🧠", layout="wide")

st.markdown("""
    <style>
    /* Eliminar márgenes superiores para que el título respire */
    .block-container { 
        padding-top: 5rem !important; 
        padding-bottom: 2rem !important;
    }
    
    /* ESTILO DEL TÍTULO VITALMIND */
    .main-title { 
        color: #10b981 !important; 
        font-size: 5.5rem !important; /* Tamaño icónico */
        font-weight: 900 !important; 
        text-align: center !important; 
        margin-bottom: 0px !important;
        line-height: 1 !important;
        letter-spacing: -2px;
    }

    .sub-header-text {
        text-align: center;
        color: #64748b;
        font-size: 1.5rem;
        margin-bottom: 40px;
    }

    .welcome-card {
        background: rgba(16, 185, 129, 0.07);
        padding: 35px;
        border-radius: 30px;
        border: 1px solid rgba(16, 185, 129, 0.3);
        text-align: center;
        max-width: 850px;
        margin: 20px auto;
    }

    .report-card { 
        padding: 30px; 
        border-radius: 25px; 
        background: rgba(16, 185, 129, 0.05); 
        border-left: 8px solid #10b981; 
        margin-top: 30px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }

    /* Adaptación de texto para legibilidad */
    [data-testid="stMarkdownContainer"] p { color: inherit; }
    </style>
    """, unsafe_allow_html=True)

# Lógica del Signo Zodiacal Automática
def obtener_signo(fecha):
    if not fecha: return "N/C"
    dia, mes = fecha.day, fecha.month
    if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19): return "Aries"
    if (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20): return "Tauro"
    if (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20): return "Géminis"
    if (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22): return "Cáncer"
    if (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22): return "Leo"
    if (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22): return "Virgo"
    if (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22): return "Libra"
    if (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21): return "Escorpio"
    if (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21): return "Sagitario"
    if (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19): return "Capricornio"
    if (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18): return "Acuario"
    return "Piscis"

# 2. ESTADO DE SESIÓN
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. PANTALLA DE ACCESO (CENTRALIZADA)
if not st.session_state.autenticado:
    st.markdown('<p class="main-title">VitalMind</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header-text">Tu aliada en bienestar inteligente</p>', unsafe_allow_html=True)
    
    st.markdown(f"""
        <div class="welcome-card">
            <p style="font-size: 1.3rem; font-weight: 600;">Para generar tu historial y proteger tu privacidad, necesitamos crear tu perfil... 💡</p>
            <p style="color: #64748b;">Completar estos datos nos ayuda a <b>dar en el clavo 🎯</b></p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        nombre = st.text_input("¿Quién sos? (Nick o Nombre)*", placeholder="Ej: SantiVital")
        # Clave obligatoria para el sentido de pertenencia y seguridad
        clave = st.text_input("Palabra Clave (Es necesaria para identificarte)*", placeholder="Elegí una palabra fácil (ej: menta)")
        sexo = st.radio("Sexo", ["Masculino", "Femenino", "Prefiero no decirlo"], index=2, horizontal=True)

    with col2:
        avatar_choice = st.selectbox("Elegí tu Avatar", ["Gato 🐱", "Ninja 🥷", "Robot 🤖", "Pirata 🏴‍☠️", "Princesa 👑", "Astronauta 👨‍🚀", "Unicornio 🦄"])
        nac_check = st.checkbox("Cargar fecha de nacimiento (Calcula tu signo automáticamente)")
        fecha_nac = st.date_input("Fecha de nacimiento", 
                                 min_value=date(1920, 1, 1), 
                                 max_value=date.today(), 
                                 value=date(2000, 1, 1)) if nac_check else None

    st.write("---")
    if st.button("🚀 Iniciar Sesión en VitalMind"):
        if nombre and clave:
            st.session_state.user_data = {
                "nombre": nombre, "clave": clave.lower(), "sexo": sexo,
                "avatar": avatar_choice, "fecha": fecha_nac.strftime('%d/%m/%Y') if fecha_nac else "N/C",
                "signo": obtener_signo(fecha_nac) if fecha_nac else "N/C"
            }
            st.session_state.autenticado = True
            st.rerun()
        else:
            st.warning("⚠️ El nombre y la palabra clave son obligatorios para proteger tu historial.")

# 4. APLICACIÓN PRINCIPAL (POST-LOGIN)
else:
    u = st.session_state.user_data
    saludo_base = "Bienvenido" if u["sexo"] == "Masculino" else "Bienvenida" if u["sexo"] == "Femenino" else "Bienvenid-"
    
    with st.sidebar:
        st.markdown(f"## {u['avatar']}")
        st.write(f"**Usuario:** {u['nombre']}")
        # Efecto visual de clave recordatoria
        pista_clave = u['clave'][:2] + "*" * (len(u['clave']) - 2)
        st.caption(f"Llave activa: `{pista_clave}`")
        st.write(f"**Signo:** {u['signo']}")
        
        st.divider()
        api_key = st.text_input("gsk-Key (Admin)", type="password")
        
        st.divider()
        if st.button("Cerrar Sesión"):
            st.session_state.autenticado = False
            st.session_state.messages = []
            st.rerun()
            
        st.markdown(f"""
            <div style="font-size: 0.75rem; color: #94a3b8; text-align: center; margin-top: 100px;">
                <b>VitalMind</b><br>
                Powered by @iagentsolution
            </div>
        """, unsafe_allow_html=True)

    # CABECERA DEL CHAT
    st.markdown(f'<p style="color: #10b981; font-size: 3.5rem; font-weight: 800; margin-top: -30px;">{saludo_base}, {u["nombre"]}</p>', unsafe_allow_html=True)

    # Sugerencias (Call to Action) para romper el hielo
    if not st.session_state.messages:
        st.write("### ¿En qué área de tu vitalidad trabajamos hoy? 💡")
        c1, c2, c3 = st.columns(3)
        with c1: st.info("**Bienestar Físico**\n\nNutrición, energía y stock de alimentos.")
        with c2: st.info("**Hábitos Vitales**\n\nCese de tabaco, rutinas y descanso.")
        with c3: st.info("**Fuerza Mental**\n\nManejo de estrés, enfoque y metas.")
        st.write("---")

    # Mostrar historial
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Función Groq integrada
    def call_vitalmind(messages, modo="chat"):
        if not api_key: return "⚠️ Ingresá la gsk-Key en la barra lateral para activar VitalMind."
        client = Groq(api_key=api_key)
        ctx = f"Usuario: {u['nombre']}, Signo: {u['signo']}, Fecha: {u['fecha']}, Sexo: {u['sexo']}."
        sys = {
            "chat": f"Sos VitalMind de @iagentsolution. {ctx} Tu objetivo es el bienestar integral. Saludá como '{saludo_base} {u['nombre']}'. Sé profesional, empático y preguntá una sola cosa por vez. Usá sus datos para personalizar el diálogo.",
            "final": "Generá el Mapa de Vida VitalMind. Un reporte profundo con causas, proyecciones y soluciones físicas/mentales. Sé inspirador."
        }
        try:
            res = client.chat.completions.create(
                model="llama-3.3-70b-versatile", 
                messages=[{"role": "system", "content": sys[modo]}] + messages, 
                temperature=0.7, 
                max_tokens=1800 if modo == "final" else 450
            )
            return res.choices[0].message.content
        except: return "⚠️ Error de conexión con el núcleo de VitalMind."

    # Entrada de Chat
    if prompt := st.chat_input("Escribí acá tu consulta o avance del día..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"): st.markdown(prompt)
        
        with st.chat_message("assistant"):
            response = call_vitalmind(st.session_state.messages)
            st.markdown(response)
            # Detección de conclusión natural
            if any(k in response.lower() for k in ["mapa de vida", "conclusión", "hoja de ruta"]):
                st.session_state.listo = True
        
        st.session_state.messages.append({"role": "assistant", "content": response})

    # Botón de Generación de Reporte
    if st.session_state.get("listo", False):
        st.divider()
        if st.button("🚀 Generar mi Mapa de Vida VitalMind"):
            with st.spinner("Sincronizando con tu perfil vital..."):
                final_res = call_vitalmind(st.session_state.messages, modo="final")
                st.markdown(f'<div class="report-card">{final_res}</div>', unsafe_allow_html=True)
                st.download_button("📥 Descargar Plan Vital", final_res, file_name=f"VitalMind_Plan_{u['nombre']}.txt")