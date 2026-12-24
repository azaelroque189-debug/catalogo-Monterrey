import streamlit as st

# Configuración de la página optimizada para móvil y escritorio
st.set_page_config(
    page_title="Sistemas Web & Apps para Negocios - Monterrey",
    page_icon="🚀",
    layout="centered",
)

# --- ESTILOS CSS PROFESIONALES Y LIMPIOS ---
st.markdown(
    """
    <style>
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    div.stContainer {
        background-color: #1e293b;
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.2);
        margin-bottom: 20px;
        border: 1px solid #334155;
    }
    .stButton button {
        background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
        color: white;
        border-radius: 12px;
        font-weight: bold;
        border: none;
        padding: 0.7rem 1.2rem;
        box-shadow: 0 4px 14px rgba(239, 68, 68, 0.3);
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        background: linear-gradient(135deg, #ef4444 0%, #f59e0b 100%);
        box-shadow: 0 6px 20px rgba(239, 68, 68, 0.5);
        transform: translateY(-2px);
    }
    .price-tag {
        color: #38bdf8;
        font-size: 24px;
        font-weight: 900;
    }
    .maintenance-tag {
        color: #facc15;
        font-size: 15px;
        font-weight: 600;
        margin-bottom: 15px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# --- ENCABEZADO COMERCIAL ---
st.title("🍔 Menú Digital Inteligente & Sistemas Web")
st.caption(
    "📍 Monterrey & Mitras Poniente | Soluciones Tecnológicas para Comercios"
    " Locales"
)

st.write(
    "¿Quieres impulsar tu pollería, taquería, restaurante o franquicia sin"
    " depender de comisiones abusivas? Todos nuestros paquetes (del 1 al 4)"
    " cuentan con *Arquitectura Dual*, diseño visual optimizado, animaciones"
    " fluidas y niveles de seguridad adaptados a tu operación."
)

st.divider()

# --- INICIALIZAR CARRITO GLOBAL ---
if "carrito" not in st.session_state:
  st.session_state.carrito = []

# --- SELECTOR DE LOS 4 PAQUETES ---
tab1, tab2, tab3, tab4 = st.tabs([
    "📦 1. Básico",
    "⚡ 2. Intermedio",
    "👑 3. Pro (IA)",
    "🏢 4. Corporativo",
])

# ==========================================
# PAQUETE 1: BÁSICO
# ==========================================
with tab1:
  with st.container():
    st.subheader("1. Menú Digital QR + Carrito Pro")
    st.markdown(
        '<p class="price-tag">Inversión: $1,500 - $3,500 MXN</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="maintenance-tag">Mantenimiento mensual opcional: $300 MXN'
        " / mes</p>",
        unsafe_allow_html=True,
    )
    st.write(
        "Ideal para negocios que inician. Con diseño limpio y la base del"
        " sistema dual."
    )
    st.markdown("""
        * 🔲 *Códigos QR Personalizados:* Listos para imprenta en mesas, barras o volantes.
        * 🎨 *Diseño Visual y Animación:* Plantilla limpia, adaptable y con transiciones visuales agradables en celular.
        * 🔐 *Arquitectura Dual Base:* Interfaz ligera donde el cliente ingresa su nombre y datos básicos para ordenar sin enredos, separando el pedido limpio.
        * 🛍️ *Modo Mesa y Pick-Up (Pasa a Recoger):* Ideal para operar sin repartidores propios.
        * 📱 *Optimización Móvil Extrema:* Carga ultrarrápida con pocos datos móviles.
        * 🛡️ *Seguridad Básica:* Protección de accesos, navegación estable y validación de datos del cliente.
        * 🛒 *Carrito Dinámico:* Envío de pedidos limpios y directos al WhatsApp del negocio.
        """)

    st.divider()
    st.write("📱 *Simulación Interactiva en Vivo (Vista del Cliente):*")

    menu_b1 = {
        "Pollo Asado Entero": 180,
        "Orden de Tacos": 95,
        "Agua de Horchata 1L": 45,
    }
    c1, c2 = st.columns(2)
    with c1:
      st.markdown("*Selecciona un platillo:*")
      for platillo, precio in menu_b1.items():
        if st.button(f"Agregar {platillo} (${precio})", key=f"b1_{platillo}"):
          st.session_state.carrito.append(
              {"nombre": platillo, "precio": precio}
          )
          st.toast(f"¡Agregado: {platillo}!")
    with c2:
      st.markdown("*Tu Pedido:*")
      if not st.session_state.carrito:
        st.info("Carrito vacío.")
      else:
        total_b1 = 0
        for item in st.session_state.carrito:
          st.write(f"- {item['nombre']} (${item['precio']})")
          total_b1 += item["precio"]
        st.write(f"*Total: ${total_b1} MXN*")
        if st.button("Vaciar Carrito", key="vaciar_b1"):
          st.session_state.carrito = []
          st.rerun()

    link_b1 = (
        "https://wa.me/5218115361915    ?text=Hola,%20me%20interesa%20contratar%20el"
        "%20Paquete%201%20Básico%20($1,500%20-%20$3,500%20MXN)."
    )
    st.link_button(
        "💬 Contratar Paquete Básico", link_b1, use_container_width=True
    )

# ==========================================
# PAQUETE 2: INTERMEDIO
# ==========================================
with tab2:
  with st.container():
    st.subheader("2. Sistema POS + Inventario + Dual Completo")
    st.markdown(
        '<p class="price-tag">Inversión: $6,500 - $9,500 MXN</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="maintenance-tag">Mantenimiento mensual opcional: $400 - $500'
        " MXN / mes</p>",
        unsafe_allow_html=True,
    )
    st.write(
        "El paquete ideal con *Sistema Dual Formal*, diseño avanzado y"
        " control total de inventarios."
    )
    st.markdown("""
        * 🔐 *Sistema Dual Conectado:* El cliente ve únicamente el menú y su carrito; el personal entra mediante contraseña a un panel interno de cocina/caja seguro y protegido.
        * 🎨 *Diseño Visual y Animación Pro:* Interfaz personalizada con los colores de la marca, efectos visuales dinámicos y fluidez superior.
        * 🔲 *Códigos QR de Alta Gama:* Diseños profesionales para mesas listos para imprimir.
        * 🛵 *Entregas Configurables:* Mesa, Pick-Up o integración con envíos externos (Uber/DiDi Flash) donde el cliente cubre el flete.
        * 💳 *Pagos en Línea Integrados:* Enlaces seguros con tarjeta (Mercado Pago).
        * 🛡️ *Seguridad Intermedia:* Control de sesiones por contraseñas de trabajadores, encriptación de datos de cobro y protección contra manipulación de carritos.
        * 🚫 *Control de Inventario en Tiempo Real:* Botón exclusivo de "Agotado" para los trabajadores en su panel.
        """)

    st.divider()
    st.write("📱 *Simulación Interactiva (Panel Dual & POS):*")

    modo_entrega = st.radio(
        "Configura cómo opera tu negocio hoy:",
        [
            "🛍️ Solo Mesa y Pick-Up (Sin repartidores)",
            "🛵 Mesa, Pick-Up + Envío Externo (Uber Flash / Motomandado)",
        ],
        key="modo_entrega_b2",
    )
    if "Sin repartidores" in modo_entrega:
      st.info(
          "✅ *Modo Pick-Up Activo:* El cliente ingresa su nombre y pasa a"
          " recoger sin hacer fila."
      )
    else:
      st.info(
          "✅ *Modo Envío Externo Activo:* El sistema incluye dirección y"
          " costo de flete para apps de entrega."
      )

    inv_col1, inv_col2 = st.columns(2)
    with inv_col1:
      st.markdown("*Panel del Trabajador (Protegido):*")
      if st.button("🔴 Apagar Platillo (Agotado)", key="agotado_btn"):
        st.warning("⚠️ Platillo desactivado del menú de clientes en tiempo real.")
    with inv_col2:
      st.markdown("*Cobro con Tarjeta (Mercado Pago):*")
      if st.button("💳 Simular Cobro POS", key="cobro_pos"):
        st.success("✅ Pago procesado y comanda enviada al panel interno.")

    link_b2 = (
        "https://wa.me/5218115361915?text=Hola,%20me%20interesa%20contratar%20el"
        "%20Paquete%202%20Intermedio%20($6,500%20-%20$9,500%20MXN)."
    )
    st.link_button(
        "💬 Contratar Paquete Intermedio", link_b2, use_container_width=True
    )

# ==========================================
# PAQUETE 3: PRO (IA)
# ==========================================
with tab3:
  with st.container():
    st.subheader("3. Automatización Total con IA (Pro)")
    st.markdown(
        '<p class="price-tag">Inversión: $13,000 - $16,500 MXN</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="maintenance-tag">Mantenimiento mensual opcional: $700 - $900'
        " MXN / mes (Soporte dedicado)</p>",
        unsafe_allow_html=True,
    )
    st.write(
        "Automatización avanzada con IA, diseño de alto impacto y arquitectura"
        " dual integrada."
    )
    st.markdown("""
        * 🤖 *Bot de IA con Arquitectura Dual:* Atiende por WhatsApp 24/7, recolecta datos del cliente y vierte la orden de forma automatizada al panel protegido de cocina.
        * 🎨 *Diseño Visual y Animación de Vanguardia:* Experiencia de usuario inmersiva, animaciones fluidas tipo app nativa y branding exclusivo de alto impacto.
        * 🔲 *Códigos QR Inteligentes:* Vinculados al sistema y mesas con ID único.
        * 🛡️ *Seguridad Avanzada:* Encriptación robusta de datos, control de tokens de IA y protección multicapa contra accesos no autorizados.
        * 📊 *Panel de Comandero y Reportes Avanzados:* Estadísticas detalladas exclusivas para el dueño.
        * ⚡ *Rendimiento Pro:* Optimizado para flujos masivos de pedidos sin caídas.
        * 🤝 *Capacitación y Soporte Directo:* Instalación presencial en Monterrey.
        """)

    st.divider()
    st.write("📱 *Simulación Interactiva (Bot de IA en WhatsApp):*")

    user_msg = st.text_input(
        "Prueba el chat de IA:",
        placeholder="Ej: Hola, soy Carlos, quiero 2 pollos para pasar a recoger...",
    )
    if user_msg:
      st.info(
          "🤖 *IA WhatsApp:* ¡Claro que sí, Carlos! Pedido registrado y"
          " enviado al panel privado de cocina de forma automática."
      )

    link_b3 = (
        "https://wa.me/5218115361915?text=Hola,%20estoy%20interesado%20en%20el"
        "%20Paquete%203%20Pro%20con%20IA%20($13,000%20-%20$16,500%20MXN)."
    )
    st.link_button("💬 Contratar Paquete Pro (IA)", link_b3, use_container_width=True)

# ==========================================
# PAQUETE 4: CORPORATIVO
# ==========================================
with tab4:
  with st.container():
    st.subheader("4. Corporativo / Franquicias (Multi-Sucursal)")
    st.markdown(
        '<p class="price-tag">Inversión: $22,000 - $28,000+ MXN</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="maintenance-tag">Mantenimiento mensual: $1,200 - $2,000 MXN'
        " / mes (Infraestructura dedicada)</p>",
        unsafe_allow_html=True,
    )
    st.write(
        "Infraestructura robusta con Sistema Dual escalado a múltiples"
        " sucursales, diseño corporativo y seguridad empresarial."
    )
    st.markdown("""
        * 🏢 *Sistema Dual Multi-Sucursal y Multi-Usuario:* Paneles internos independientes protegidos con contraseña para los gerentes, cajeros y personal de cada sucursal (Mitras, Centro, San Nicolás).
        * 🎨 *Diseño Visual Corporativo Personalizado:* Interfaz diseñada bajo manual de identidad de la marca con animaciones institucionales fluidas.
        * 🔲 *Códigos QR Corporativos:* Enrutamiento inteligente por sucursal.
        * 🛡️ *Seguridad de Nivel Empresarial (Enterprise):* Servidor dedicado exclusivo, respaldos automáticos diarios, contraseñas cifradas por roles y máxima robustez contra caídas.
        * 🛵 *Módulo de Flotilla y Repartidores Propios:* Gestión y control en tiempo real del equipo de entrega.
        * 📈 *Analítica Ejecutiva Centralizada:* Reportes consolidados y control total de inventarios.
        * 🚨 *Soporte Prioritario 24/7:* Atención directa y urgente.
        """)

    st.divider()
    st.write("📱 *Simulación Interactiva (Panel Multi-Sucursal Dual):*")

    sucursal = st.selectbox(
        "Elegir sucursal activa:",
        ["Mitras Poniente", "Centro Monterrey", "San Nicolás"],
    )
    st.success(
        f"Conectado al Servidor Dedicado de la sucursal: *{sucursal}*. Sistema"
        " dual operativo con diseño corporativo y seguridad empresarial."
    )

    link_b4 = (
        "https://wa.me/5218115361915?text=Hola,%20me%20interesa%20cotizar%20el"
        "%20Paquete%204%20Corporativo%20Multi-Sucursal%20($22,000+%20MXN)."
    )
    st.link_button(
        "💬 Contratar Paquete Corporativo", link_b4, use_container_width=True
    )

st.divider()

# --- BARRA LATERAL ---
with st.sidebar:
  st.title("🛠️ Panel Comercial")
  st.write("Tu herramienta de ventas lista para Monterrey.")
  st.divider()
  st.success("✅ *Costos Operativos Base:* $0 para ti (Nube gratuita / local).")
  st.info(
      "💡 *Tip:* Recuerda destacar que *todos los paquetes* incluyen su"
      " diseño visual, animaciones, arquitectura dual y niveles de seguridad"
      " específicos."
  )