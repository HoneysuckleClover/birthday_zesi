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

/* Sembunyikan header bawaan Streamlit yang nutupin konten di mobile */
header[data-testid="stHeader"] {
    display: none !important;
}

/* BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 12% 18%, rgba(255, 214, 229, 0.55) 0%, transparent 38%),
        radial-gradient(circle at 88% 82%, rgba(255, 228, 238, 0.55) 0%, transparent 40%),
        linear-gradient(135deg, #fff7fa 0%, #ffeef4 55%, #fff9fb 100%);
    color: #754b5b;
}

/* Ruang atas cukup supaya caption tidak terpotong */

.block-container {
    max-width: 880px;
    padding-top: 3.5rem !important;
    padding-bottom: 3rem;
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

/* HEADER CAPTION — jelas, kontras, tidak hilang */

.header-caption {
    display: block;
    width: fit-content;
    margin: 0 auto 0.6rem auto;
    padding: 8px 20px;
    text-align: center;
    color: #6f2d49;
    background: #fffafd;
    border: 1.8px dashed #d98fa9;
    border-radius: 999px;
    font-size: 12px;
    letter-spacing: 2.5px;
    font-weight: 800;
    text-transform: uppercase;
    box-shadow: 0 2px 0 rgba(217, 143, 169, 0.45);
    position: relative;
    z-index: 2;
}

/* TOMBOL — gaya handmade */

.stButton > button {
    background: #fffdf9;
    color: #96476a;
    font-family: Georgia, serif;
    font-weight: 600;
    font-size: 14px;
    padding: 9px 14px;
    border: 1.6px solid #e3a9be;
    border-radius: 14px 20px 16px 22px;
    box-shadow: 2px 3px 0 rgba(227, 169, 190, 0.45);
    transition: all 0.18s ease;
    width: 100%;
}

.stButton > button:hover {
    background: #ffe6ef;
    color: #7f3857;
    border-color: #cf8ea6;
    transform: translate(-1px, -2px) rotate(-0.6deg);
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
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(2) > button {
    border-radius: 12px 22px 14px 18px;
    transform: rotate(0.7deg);
    background: #fffaf4;
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(3) > button {
    border-radius: 20px 14px 22px 12px;
    transform: rotate(-0.5deg);
}
div[data-testid="stHorizontalBlock"] .stButton:nth-child(4) > button {
    border-radius: 14px 18px 12px 20px;
    transform: rotate(0.9deg);
    background: #fffaf4;
}

/* CARD */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.82);
    border: 1.6px dashed #ecc3d3;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 3px 4px 0 rgba(236, 195, 211, 0.35);
}

/* LETTER */

.letter-heading {
    text-align: center;
    color: #b56b88;
    font-size: 16px;
    letter-spacing: 2px;
    font-weight: bold;
    margin-bottom: 8px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #b78398;
    font-size: 12px;
    margin-top: 35px;
    line-height: 1.6;
}

.footer h3 {
    margin: 6px 0;
    color: #a34f70;
    font-family: Georgia, serif;
}

/* AUDIO */

audio {
    width: 100%;
    border-radius: 12px;
}

/* DIVIDER */

hr {
    border: none;
    border-top: 1.6px dashed #ecc3d3;
    margin: 1.2rem 0;
}

/* MOBILE */

@media (max-width: 600px) {

    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 3.2rem !important;
    }

    h1 {
        font-size: 30px !important;
    }

    h2 {
        font-size: 24px !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 12px;
    }

    .stButton > button {
        padding: 8px 10px;
        font-size: 13px;
    }

    .header-caption {
        font-size: 10px;
        letter-spacing: 1.8px;
        padding: 7px 14px;
        margin-bottom: 0.5rem;
    }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div style="height: 10px;"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="header-caption">♡ A Little Birthday Surprise ♡</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div style="height: 6px;"></div>',
    unsafe_allow_html=True
)

st.markdown("---")


# =====================================================
# MUSIC
# =====================================================

st.markdown("🎵 **A little music for your special day**")

if MUSIC_FILE.exists():
    with open(MUSIC_FILE, "rb") as music:
        st.audio(music.read(), format="audio/mp3")
else:
    st.caption("File musik belum ditemukan. Letakkan music.mp3 di folder assets.")

st.markdown("---")


# =====================================================
# NAVIGATION
# =====================================================

halaman = [
    "Home",
    "Our Memories",
    "Birthday Letter",
    "Make a Wish"
]

kolom_nav = st.columns(4, gap="small")

for kolom, nama in zip(kolom_nav, halaman):
    with kolom:
        st.button(
            nama,
            key=f"nav_{nama}",
            use_container_width=True,
            on_click=pindah_halaman,
            args=(nama,)
        )


st.markdown("---")


# =====================================================
# HALAMAN HOME
# =====================================================

if st.session_state.halaman_aktif == "Home":

    st.markdown(
        '<p class="header-caption">A Special Day For Someone Special</p>',
        unsafe_allow_html=True
    )

    st.title(f"🎀 Happy Birthday, {NAMA_TEMAN}!")

    st.subheader("Today is all about you! 💗")

    st.write(
        "A little surprise has been prepared just for you. "
        "I hope this little website can make your special day "
        "even more memorable."
    )

    st.write("✨ 💗 🎂 🎀 ✨")

    with st.container(border=True):
        st.markdown("### A Day Full of Happiness")

        st.write(
            "May your new chapter be filled with beautiful moments, "
            "unexpected happiness, genuine smiles, and endless love."
        )

        st.write(
            "You deserve all the wonderful things this world has to offer. 💕"
        )

    st.markdown("")

    st.markdown("### Explore Your Surprise")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 📸 Our Memories")
            st.write("A collection of beautiful memories.")

            st.button(
                "See Memories →",
                key="home_memories",
                use_container_width=True,
                on_click=pindah_halaman,
                args=("Our Memories",)
            )

    with col2:
        with st.container(border=True):
            st.markdown("### 💌 Birthday Letter")
            st.write("A little message from the heart.")

            st.button(
                "Read Letter →",
                key="home_letter",
                use_container_width=True,
                on_click=pindah_halaman,
                args=("Birthday Letter",)
            )

    with st.container(border=True):
        st.markdown("### 🕯️ Make a Wish")
        st.write("Close your eyes and make a beautiful wish.")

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

    st.title("Our Memories 📸")

    st.write(
        "Every picture has a story, and every story has a memory."
    )

    st.markdown("---")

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

    st.markdown("---")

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
            "<div style='text-align:center; font-size:35px;'>💌</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="
                font-size: 15px;
                line-height: 1.75;
                color: #795766;
                white-space: pre-line;
                padding: 8px 10px;
                text-align: left;
            ">
{ISI_SURAT}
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

    st.subheader("Close your eyes and make a wish.")

    st.write(
        "Take a deep breath, think of something beautiful, "
        "and let your wish come true. 💗"
    )

    st.markdown("")

    with st.container(border=True):

        st.markdown(
            """
            <div style="
                text-align:center;
                font-size:65px;
                padding:15px;
            ">
                🎂 🕯️ 🎈
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            "<h3 style='text-align:center;'>It's Your Day! 💗</h3>",
            unsafe_allow_html=True
        )

        st.write(
            "May all your wishes find their way to reality."
        )

        st.markdown("")

        if st.button(
            "✨ Blow the Candle & Make a Wish ✨",
            key="blow_candle",
            use_container_width=True
        ):

            st.balloons()

            st.success(
                "Happy Birthday! May your wishes come true! 💗"
            )

            st.snow()

    st.markdown("---")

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

st.markdown("---")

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