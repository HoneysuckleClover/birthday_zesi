import streamlit as st
from pathlib import Path

# =====================================================
# KONFIGURASI
# =====================================================

st.set_page_config(
    page_title="A Little Birthday Surprise 💗",
    page_icon="🎀",
    layout="centered",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
GALERI_DIR = ASSETS_DIR / "galeri"
MUSIC_FILE = ASSETS_DIR / "music.mp3"

NAMA_TEMAN = "BESTIE"

ISI_SURAT = """Hai, bestie! 💗

Happy birthday!

Hari ini adalah hari spesial untuk seseorang yang sangat berharga.

Terima kasih sudah menjadi bagian dari cerita dan perjalanan hidup ini.

Semoga di umur yang baru ini, kamu selalu diberikan kesehatan, kebahagiaan, dan banyak hal baik.

Semoga semua impian yang selama ini kamu simpan bisa satu per satu menjadi kenyataan.

Jangan terlalu keras pada dirimu sendiri. Kamu sudah melakukan yang terbaik sampai sejauh ini.

Tetap jadi dirimu yang ceria, kuat, dan luar biasa.

Once again, happy birthday!

With lots of love,
Your Best Friend 💗"""


# =====================================================
# SESSION STATE
# =====================================================

if "halaman_aktif" not in st.session_state:
    st.session_state.halaman_aktif = "Home"


def pindah_halaman(nama_halaman):
    st.session_state.halaman_aktif = nama_halaman


# =====================================================
# CSS DESIGN
# =====================================================

st.markdown("""
<style>

/* Sembunyikan header bawaan Streamlit */
header[data-testid="stHeader"] {
    display: none !important;
}

/* BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 10% 15%, rgba(255, 196, 222, 0.65) 0%, transparent 40%),
        radial-gradient(circle at 90% 20%, rgba(255, 225, 235, 0.7) 0%, transparent 45%),
        radial-gradient(circle at 50% 95%, rgba(255, 210, 228, 0.55) 0%, transparent 50%),
        linear-gradient(160deg, #fff8fb 0%, #ffeef5 48%, #fff5f9 100%);
    color: #754b5b;
}

.block-container {
    max-width: 880px;
    padding-top: 2.8rem !important;
    padding-bottom: 3rem;
    position: relative;
    z-index: 1;
}

/* TYPOGRAPHY */

h1, h2, h3 {
    color: #a34f70 !important;
    font-family: Georgia, "Times New Roman", serif;
    letter-spacing: 0.3px;
}

p, li {
    color: #795766;
}

/* ANIMASI MASUK */

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}

@keyframes floaty {
    0%, 100% { transform: translateY(0) rotate(-2deg); }
    50%      { transform: translateY(-6px) rotate(2deg); }
}

@keyframes shimmer {
    0%   { background-position: 0% 50%; }
    100% { background-position: 200% 50%; }
}

/* HEADER CAPTION */

.header-caption {
    display: block;
    width: fit-content;
    margin: 0 auto 0.7rem auto;
    padding: 7px 18px;
    text-align: center;
    color: #6f2d49;
    background: #fffafd;
    border: 1.8px dashed #d98fa9;
    border-radius: 999px;
    font-size: 11px;
    letter-spacing: 2.4px;
    font-weight: 800;
    text-transform: uppercase;
    box-shadow: 0 2px 0 rgba(217, 143, 169, 0.45);
    animation: fadeUp 0.6s ease both;
}

/* HERO BANNER */

.hero {
    position: relative;
    margin: 0.4rem 0 1.2rem 0;
    padding: 26px 22px 24px 22px;
    border-radius: 26px;
    background:
        radial-gradient(circle at 20% 10%, rgba(255, 255, 255, 0.9), transparent 55%),
        linear-gradient(135deg, #ffe3ee 0%, #ffd3e2 45%, #ffe9f0 100%);
    border: 2px dashed #e6a9c0;
    box-shadow: 5px 6px 0 rgba(230, 169, 192, 0.35);
    overflow: hidden;
    animation: fadeUp 0.7s ease both;
}

.hero::after {
    content: "🎀";
    position: absolute;
    top: -6px;
    right: -2px;
    font-size: 54px;
    opacity: 0.35;
    transform: rotate(12deg);
}

.hero-badge {
    display: inline-block;
    background: #fffafd;
    color: #a34f70;
    border: 1.5px solid #e3a9be;
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.hero-title {
    font-family: Georgia, serif;
    font-size: 32px;
    line-height: 1.15;
    color: #8f3d62;
    font-weight: 700;
    margin: 0 0 6px 0;
}

.hero-sub {
    font-size: 15px;
    color: #8a5a6e;
    margin: 0;
}

/* TOMBOL — handmade, tidak seragam */

.stButton > button {
    background: #fffdf9;
    color: #96476a;
    font-family: Georgia, serif;
    font-weight: 600;
    font-size: 14px;
    padding: 10px 14px;
    border: 1.6px solid #e3a9be;
    border-radius: 14px 20px 16px 22px;
    box-shadow: 2px 3px 0 rgba(227, 169, 190, 0.45);
    transition: all 0.18s ease;
    width: 100%;
    animation: fadeUp 0.5s ease both;
}

.stButton > button:hover {
    background: #ffe6ef;
    color: #7f3857;
    border-color: #cf8ea6;
    transform: translate(-1px, -2px) rotate(-0.8deg);
    box-shadow: 4px 6px 0 rgba(227, 169, 190, 0.5);
}

.stButton > button:active {
    transform: translate(1px, 1px);
    box-shadow: 1px 1px 0 rgba(227, 169, 190, 0.5);
}

/* Variasi tombol navigasi */

div[data-testid="stHorizontalBlock"] .stButton:nth-child(1) > button {
    border-radius: 18px 12px 20px 14px;
    transform: rotate(-0.8deg);
    background: #fff7fb;
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(2) > button {
    border-radius: 12px 22px 14px 18px;
    transform: rotate(0.7deg);
    background: #fffaf2;
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(3) > button {
    border-radius: 20px 14px 22px 12px;
    transform: rotate(-0.5deg);
    background: #fef7ff;
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(4) > button {
    border-radius: 14px 18px 12px 20px;
    transform: rotate(0.9deg);
    background: #fff6f3;
}

/* CARD */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.85);
    border: 1.6px dashed #ecc3d3;
    border-radius: 20px;
    padding: 18px;
    box-shadow: 4px 5px 0 rgba(236, 195, 211, 0.35);
    animation: fadeUp 0.6s ease both;
}

/* KARTU FITUR BERWARNA */

.feature-card {
    border-radius: 20px;
    padding: 18px;
    border: 1.6px dashed #e3a9be;
    box-shadow: 4px 5px 0 rgba(236, 195, 211, 0.35);
    animation: fadeUp 0.6s ease both;
    height: 100%;
}

.feature-card h3 {
    margin: 0 0 6px 0;
}

.feature-card p {
    margin: 0 0 10px 0;
    font-size: 14px;
}

.feature-pink   { background: #fff3f8; }
.feature-peach  { background: #fff6ef; }
.feature-lilac  { background: #fbf4ff; }
.feature-cream  { background: #fffdf5; }

/* SURAT */

.letter-paper {
    position: relative;
    background:
        linear-gradient(#fffdfb, #fffdfb) padding-box,
        repeating-linear-gradient(
            to bottom,
            transparent 0px,
            transparent 27px,
            rgba(227, 169, 190, 0.25) 28px
        ) border-box;
    border: 1.6px dashed #e6a9c0;
    border-radius: 18px;
    padding: 22px 20px;
    box-shadow: 5px 6px 0 rgba(230, 169, 192, 0.3);
}

.letter-paper::before {
    content: "💌";
    position: absolute;
    top: -14px;
    left: 18px;
    font-size: 28px;
    transform: rotate(-8deg);
}

.letter-text {
    font-size: 15px;
    line-height: 1.85;
    color: #6f4a5a;
    white-space: pre-line;
}

/* WISH CARD */

.wish-stage {
    text-align: center;
    padding: 26px 16px 18px 16px;
    border-radius: 24px;
    background:
        radial-gradient(circle at 50% 0%, rgba(255, 255, 255, 0.9), transparent 60%),
        linear-gradient(135deg, #fff2f7 0%, #ffe4ee 100%);
    border: 2px dashed #e6a9c0;
    box-shadow: 5px 6px 0 rgba(230, 169, 192, 0.3);
    animation: fadeUp 0.6s ease both;
}

.cake-emoji {
    font-size: 68px;
    display: inline-block;
    animation: floaty 3.2s ease-in-out infinite;
}

.wish-title {
    font-family: Georgia, serif;
    font-size: 22px;
    color: #8f3d62;
    margin: 8px 0 4px 0;
}

.wish-sub {
    font-size: 14px;
    color: #8a5a6e;
    margin: 0 0 8px 0;
}

/* PITA DIVIDER */

.ribbon {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 1.4rem 0;
    color: #d98fa9;
}

.ribbon::before,
.ribbon::after {
    content: "";
    flex: 1;
    border-top: 1.6px dashed #ecc3d3;
}

.ribbon span {
    font-size: 14px;
    letter-spacing: 2px;
    color: #c9779a;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #b78398;
    font-size: 12px;
    margin-top: 30px;
    line-height: 1.7;
    padding: 18px 12px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.6);
    border: 1.6px dashed #ecc3d3;
}

.footer h3 {
    margin: 6px 0;
    color: #a34f70;
    font-family: Georgia, serif;
    letter-spacing: 1px;
}

/* AUDIO */

audio {
    width: 100%;
    border-radius: 12px;
}

/* MOBILE */

@media (max-width: 600px) {

    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 2.4rem !important;
    }

    h1 { font-size: 28px !important; }
    h2 { font-size: 22px !important; }

    .hero-title { font-size: 24px; }
    .hero-sub   { font-size: 13px; }
    .hero       { padding: 20px 16px; }

    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 12px;
    }

    .stButton > button {
        padding: 9px 10px;
        font-size: 12.5px;
    }

    .header-caption {
        font-size: 10px;
        letter-spacing: 1.6px;
        padding: 6px 12px;
    }

    .letter-paper { padding: 18px 14px; }
    .letter-text  { font-size: 14px; line-height: 1.75; }

    .cake-emoji { font-size: 56px; }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<p class="header-caption">♡ A Little Birthday Surprise ♡</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
    unsafe_allow_html=True
)


# =====================================================
# MUSIC
# =====================================================

st.markdown("🎵 **A little music for your special day**")

if MUSIC_FILE.exists():
    with open(MUSIC_FILE, "rb") as music:
        st.audio(music.read(), format="audio/mp3")
else:
    st.caption("File musik belum ditemukan. Letakkan music.mp3 di folder assets.")

st.markdown(
    '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
    unsafe_allow_html=True
)


# =====================================================
# NAVIGATION
# =====================================================

halaman = [
    "🏠 Home",
    "📸 Our Memories",
    "💌 Birthday Letter",
    "🕯️ Make a Wish"
]

label_ke_halaman = {
    "🏠 Home": "Home",
    "📸 Our Memories": "Our Memories",
    "💌 Birthday Letter": "Birthday Letter",
    "🕯️ Make a Wish": "Make a Wish"
}

kolom_nav = st.columns(4, gap="small")

for kolom, label in zip(kolom_nav, halaman):
    with kolom:
        st.button(
            label,
            key=f"nav_{label}",
            use_container_width=True,
            on_click=pindah_halaman,
            args=(label_ke_halaman[label],)
        )


st.markdown(
    '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
    unsafe_allow_html=True
)


# =====================================================
# HALAMAN HOME
# =====================================================

if st.session_state.halaman_aktif == "Home":

    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-badge">✨ Today is your day</div>
            <div class="hero-title">🎀 Happy Birthday,<br>{NAMA_TEMAN}!</div>
            <p class="hero-sub">
                A little surprise, made with love, just for you. 💗
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("✨ 💗 🎂 🎀 ✨")

    with st.container(border=True):
        st.markdown("### 🌷 A Day Full of Happiness")

        st.write(
            "May your new chapter be filled with beautiful moments, "
            "unexpected happiness, genuine smiles, and endless love."
        )

        st.write(
            "You deserve all the wonderful things this world has to offer. 💕"
        )

    st.markdown("### Explore Your Surprise")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="feature-card feature-pink">
                <h3>📸 Our Memories</h3>
                <p>A collection of beautiful memories.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.button(
            "See Memories →",
            key="home_memories",
            use_container_width=True,
            on_click=pindah_halaman,
            args=("Our Memories",)
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card feature-peach">
                <h3>💌 Birthday Letter</h3>
                <p>A little message from the heart.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.button(
            "Read Letter →",
            key="home_letter",
            use_container_width=True,
            on_click=pindah_halaman,
            args=("Birthday Letter",)
        )

    st.markdown(
        """
        <div class="feature-card feature-lilac">
            <h3>🕯️ Make a Wish</h3>
            <p>Close your eyes and make a beautiful wish.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.button(
        "Make a Wish →",
        key="home_wish",
        use_container_width=True,
        on_click=pindah_halaman,
        args=("Make a Wish",)
    )


# =====================================================
# HALAMAN OUR MEMORIES
# =====================================================

elif st.session_state.halaman_aktif == "Our Memories":

    st.markdown(
        '<p class="header-caption">Every Picture Has A Story</p>',
        unsafe_allow_html=True
    )

    st.title("Our Memories 📸")

    st.write(
        "Every picture has a story, and every story has a memory."
    )

    st.markdown(
        '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
        unsafe_allow_html=True
    )

    if GALERI_DIR.exists():

        daftar_foto = sorted([
            foto for foto in GALERI_DIR.iterdir()
            if foto.suffix.lower() in [
                ".jpg", ".jpeg", ".png", ".webp"
            ]
        ])

        if daftar_foto:

            for i in range(0, len(daftar_foto), 2):

                kolom = st.columns(2)

                for col, foto in zip(
                    kolom,
                    daftar_foto[i:i + 2]
                ):

                    with col:
                        st.image(
                            str(foto),
                            caption=foto.stem.replace("_", " "),
                            use_container_width=True
                        )

        else:
            st.info(
                "Belum ada foto. Tambahkan foto ke folder assets/galeri."
            )

    else:
        st.warning("Folder assets/galeri belum ditemukan.")

    st.markdown(
        '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "### 💗 Little moments, unforgettable memories."
    )

    st.write(
        "Some memories may fade, but the happiness they brought "
        "will always have a special place."
    )


# =====================================================
# HALAMAN BIRTHDAY LETTER
# =====================================================

elif st.session_state.halaman_aktif == "Birthday Letter":

    st.markdown(
        '<p class="header-caption">A Message From The Heart</p>',
        unsafe_allow_html=True
    )

    st.title("A Letter For You 💌")

    st.caption("Some words that I want you to remember.")

    st.markdown("")

    with st.container(border=True):

        st.markdown(
            f"""
            <div class="letter-paper">
                <div class="letter-text">{ISI_SURAT}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("")

    st.markdown(
        """
        <div style="
            text-align: center;
            color: #b56b88;
            font-family: Georgia, serif;
        ">
            With lots of love,
            <h3>Your Best Friend 💗</h3>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# HALAMAN MAKE A WISH
# =====================================================

elif st.session_state.halaman_aktif == "Make a Wish":

    st.markdown(
        '<p class="header-caption">One Last Surprise</p>',
        unsafe_allow_html=True
    )

    st.title("Make A Wish! ✨")

    st.write(
        "Take a deep breath, think of something beautiful, "
        "and let your wish come true. 💗"
    )

    st.markdown("")

    st.markdown(
        """
        <div class="wish-stage">
            <div class="cake-emoji">🎂</div>
            <div class="wish-title">It's Your Day! 💗</div>
            <p class="wish-sub">
                May all your wishes find their way to reality.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")

    if st.button(
        "✨ Blow the Candle & Make a Wish ✨",
        key="blow_candle",
        use_container_width=True
    ):

        st.balloons()
        st.success("Happy Birthday! May your wishes come true! 💗")
        st.snow()

    st.markdown(
        '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
        unsafe_allow_html=True
    )

    st.markdown("### A Wish Just For You")

    st.write(
        "May happiness follow you wherever you go. "
        "May your days be filled with love, laughter, "
        "and countless reasons to smile."
    )

    st.write("You deserve the best. Always! 💕")


# =====================================================
# FOOTER
# =====================================================

st.markdown(
    '<div class="ribbon"><span>✦ ♡ ✦</span></div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="footer">
        <p>Your Special Day</p>
        <h3>HAPPY BIRTHDAY! 🎂</h3>
        <p>Made with ♡ and lots of love.</p>
        <p>A little birthday surprise just for you.</p>
    </div>
    """,
    unsafe_allow_html=True
)