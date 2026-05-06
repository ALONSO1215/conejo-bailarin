import streamlit as st
import time

# Configuración de la página para que se vea bien en móviles
st.set_page_config(page_title="Bunny Dance", page_icon="🐰")

st.title("🐰 Conejo Bailarín")
st.write("Presiona el botón para que el conejo empiece la fiesta.")

# Estados del conejo (frames de animación)
frames = [
    "(   )\n( o.o )\n( > 🥕 >",
    "(   )\n( o.o )\n< 🥕 < )",
    "(   )\n( -.- )\n(  > 🥕 >",
    "(   )\n( ^.^ )\n< 🥕 < )"
]

# Espacio vacío para actualizar la animación
placeholder = st.empty()

# Botón de control
if st.button("¡Que comience el baile!"):
    st.balloons() # Efecto visual de celebración
    for i in range(30):  # Duración del baile
        frame = frames[i % len(frames)]
        # Usamos markdown con bloque de código para mantener el formato ASCII
        placeholder.code(frame, language=None)
        time.sleep(0.3)
    st.success("¡Vaya ritmo!")
else:
    placeholder.code(frames[0], language=None)

st.info("💡 Tip: En celular, gira la pantalla para verlo más grande.")