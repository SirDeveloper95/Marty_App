import streamlit as st
import random

# --- Mood e frasi personalizzate ---
moods = [
    {"mood": "Pigra chic", "frase": "Martina oggi ha deciso che il mondo può aspettare. Tu no.", "colore": "beige caffè"},
    {"mood": "Filosofica", "frase": "Martina ascolta questa canzone e si perde nei suoi pensieri fumosi.", "colore": "grigio fumo"},
    {"mood": "In pausa", "frase": "Martina ha trovato la canzone perfetta per una pausa sacra: caffè, sigaretta e silenzio.", "colore": "marrone caldo"},
    {"mood": "Sociale", "frase": "Martina condivide questa canzone solo con chi la capisce davvero.", "colore": "rosa tenue"},
    {"mood": "Ironica", "frase": "Martina è troppo profonda per questa playlist. O troppo pigra.", "colore": "verde oliva"},
    {"mood": "Sognante", "frase": "Martina oggi ha la testa tra le nuvole glitterate.", "colore": "azzurro cielo"},
    {"mood": "Ribelle", "frase": "Martina ascolta questa canzone e diventa una rockstar silenziosa.", "colore": "rosso fuoco"},
    {"mood": "Minimalista", "frase": "Martina ha bisogno solo di una nota per sentirsi completa.", "colore": "bianco latte"},
    {"mood": "Vintage", "frase": "Martina oggi è in modalità vinile e nostalgia.", "colore": "verde salvia"},
    {"mood": "Introspettiva", "frase": "Martina si specchia nella musica e trova nuove domande.", "colore": "blu notte"},
    {"mood": "Distratta", "frase": "Martina ha messo play e si è persa tra le nuvole.", "colore": "grigio perla"},
    {"mood": "Creativa", "frase": "Martina trasforma ogni nota in un'idea brillante.", "colore": "giallo limone"},
    {"mood": "Zen", "frase": "Martina respira, ascolta e lascia andare.", "colore": "verde menta"},
    {"mood": "Caotica", "frase": "Martina è un mix di playlist e pensieri sparsi.", "colore": "fucsia elettrico"},
    {"mood": "Elegante", "frase": "Martina oggi è una sinfonia in slow motion.", "colore": "blu petrolio"},
    {"mood": "Curiosa", "frase": "Martina vuole sapere cosa succede dopo il ritornello.", "colore": "arancione albicocca"},
    {"mood": "Notturna", "frase": "Martina ascolta questa canzone solo dopo mezzanotte.", "colore": "nero velluto"},
    {"mood": "Distruttiva", "frase": "Martina oggi vuole solo bassi forti e pensieri deboli.", "colore": "grigio cemento"},
    {"mood": "Sensibile", "frase": "Martina si commuove al secondo accordo.", "colore": "rosa cipria"},
    {"mood": "Cinematografica", "frase": "Martina è la protagonista del suo film interiore.", "colore": "blu oceano"},
    {"mood": "Energica", "frase": "Martina balla anche se è seduta.", "colore": "arancione mandarino"},
    {"mood": "Misteriosa", "frase": "Martina non dice nulla, ma la sua playlist parla.", "colore": "viola profondo"},
    {"mood": "Romantica", "frase": "Martina oggi ha il cuore in modalità stereo.", "colore": "rosso ciliegia"},
    {"mood": "Distratta", "frase": "Martina ha dimenticato cosa stava ascoltando, ma le piace.", "colore": "grigio nebbia"},
    {"mood": "Onirica", "frase": "Martina sogna a occhi aperti con questa melodia.", "colore": "lavanda"},
    {"mood": "Caffè-dipendente", "frase": "Martina non ascolta musica senza una tazza fumante.", "colore": "moka scuro"},
    {"mood": "Sospesa", "frase": "Martina è tra una nota e un pensiero.", "colore": "blu ghiaccio"},
    {"mood": "Rilassata", "frase": "Martina ha trovato il ritmo perfetto per non fare nulla.", "colore": "verde bosco"},
    {"mood": "Esistenziale", "frase": "Martina si chiede se la musica la capisca davvero.", "colore": "grigio luna"},
    {"mood": "Assente", "frase": "Martina ha premuto play, ma è altrove.", "colore": "bianco nebbia"}
]

# --- Configurazione pagina ---
st.set_page_config(page_title="Marty's Mood Machine", page_icon="🎧", layout="centered")

# --- Gestione schermate ---
if "pagina" not in st.session_state:
    st.session_state.pagina = "home"

# --- Schermata 1: Home ---
if st.session_state.pagina == "home":
    st.title("🎧 Marty's Mood Machine")
    st.image("martina_chibi.png", caption="Martina in modalità chill ☕", width=300)
    st.write("Benvenuta nella macchina dei mood. Pronta a scoprire il tuo stato d’animo musicale?")
    if st.button("Scopri il tuo mood del giorno"):
        st.session_state.pagina = "mood"

# --- Schermata 2: Mood Generator ---
elif st.session_state.pagina == "mood":
    st.title("🎶 Il tuo mood musicale di oggi")
    canzone = st.text_input("Scrivi il nome della canzone che stai ascoltando")

    if canzone:
        scelta = random.choice(moods)
        st.markdown(f"### {scelta['frase']}")
        st.markdown(f"**Mood del giorno:** {scelta['mood']}")
        st.markdown(f"**🎨 Il colore del giorno in base al tuo mood è:** `{scelta['colore']}`")

    if st.button("🔙 Torna alla home"):
        st.session_state.pagina = "home"
