import streamlit as st
import time

# 1. MODERN & GENÇ GAMING TEMASI (CSS)
st.set_page_config(page_title="GamerTime Ultra | Genç Gaming Hub", layout="wide")

st.markdown("""
    <style>
    /* Ana arkaplan ve yazı tipi */
    .stApp { background-color: #0d1117; color: #c9d1d9; font-family: 'Segoe UI', sans-serif; }
    
    /* Neon Başlıklar */
    h1, h2, h3 { color: #58a6ff !important; text-transform: uppercase; letter-spacing: 2px; }
    
    /* Oyun Kartları */
    .gamer-card {
        background: linear-gradient(135deg, #161b22 0%, #21262d 100%);
        border-radius: 15px; padding: 20px;
        border-left: 5px solid #58a6ff;
        box-shadow: 0 8px 16px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    
    /* Butonlar - Neon Efekt */
    div.stButton > button:first-child {
        background-color: #238636 !important; color: white !important;
        font-weight: bold; border-radius: 10px; width: 100%; border: none;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover { background-color: #2ea043 !important; transform: scale(1.02); }
    
    /* Selectbox ve Input */
    .stSelectbox, .stTextInput { border-radius: 10px; }
    </style>
""", unsafe_allow_html=True)

# 2. PROJEMİZİN BAŞLIĞI
st.markdown("<h1 style='text-align: center;'>⚡ GAMERTIME ULTRA</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8b949e;'>Gençlerin favori sistem & performans merkezi.</p>", unsafe_allow_html=True)
st.write("---")

# 3. VERİ GİRİŞ ALANI (MODERN DÜZEN)
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### 🛠️ Donanım Ayarları")
    os_seç = st.selectbox("İşletim Sistemi:", ["Windows 11", "Linux (Arch/Mint)", "macOS"])
    ram_seç = st.slider("RAM Miktarı (GB):", 2, 32, 8, step=2)
    cekirdek_seç = st.selectbox("İşlemci Çekirdeği:", [2, 4, 6, 8, 12])
    
with col2:
    st.markdown("### 🎮 Oyun Seçimi")
    # Örnek oyun listesi
    oyunlar = ["Valorant", "Minecraft", "GTA V", "Cyberpunk 2077", "League of Legends"]
    oyun_seç = st.selectbox("Hangi oyunu merak ediyorsun?", oyunlar)
    
    if st.button("SİSTEMİ ANALİZ ET 🚀"):
        with st.spinner("Donanımın test ediliyor..."):
            time.sleep(1)
            # Burada mantıksal hesaplama sonuçları kart şeklinde gösterilecek
            st.markdown("""
                <div class='gamer-card'>
                    <h3>ANALİZ SONUCU: AKICI ✅</h3>
                    <p>Sisteminiz bu oyunu %100 performansla çalıştırmak için yeterli. <b>Lubuntu</b> veya <b>Arch</b> gibi hafif bir Linux dağıtımı ile %15 daha fazla FPS alabilirsin!</p>
                </div>
            """, unsafe_allow_html=True)

st.write("---")
# 4. SOSYAL & İSTEK ALANI
st.markdown("### 📢 İSTEK BÖLÜMÜ")
with st.expander("Sitede olmayan bir oyun mu var? Hemen eklet!"):
    istek_adi = st.text_input("Oyun adı:")
    if st.button("BİLDİRİMİ GÖNDER"):
        st.success(f"'{istek_adi}' veritabanı ekibimize iletildi!")
