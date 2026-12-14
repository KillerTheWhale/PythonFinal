
import streamlit as st
from PIL import Image, ImageEnhance, ImageOps
from animal_classifier import identify_animal
import hashlib


st.set_page_config(
    page_title="Who's That Animal?",
    page_icon="",
    layout="centered"
)


if "image_hash" not in st.session_state:
    st.session_state.image_hash = None

if "results" not in st.session_state:
    st.session_state.results = None

if "revealed" not in st.session_state:
    st.session_state.revealed = False

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cherry+Bomb+One&family=Nunito:wght@400;500;600;700;800;900&display=swap');

/* BACKGROUND */

.stApp {
    background: #B9E4F7;
    font-family: 'Nunito', sans-serif;
}

.block-container {
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

/* HEADER */

.main-title {
    font-family: 'Cherry Bomb One', cursive;
    color: #FF9FBA;
    font-size: 50px;
    text-align: center;
    text-shadow: 3px 4px 0px #78A9D5;
    margin-bottom: 5px;
}

.subtitle {
    font-family: 'Nunito', sans-serif;
    color: white;
    font-size: 15px;
    font-weight: 900;
    text-align: center;
    margin-bottom: 30px;
}

/* HEADINGS */

.game-heading {
    font-family: 'Cherry Bomb One', cursive;
    color: #78A9D5;
    font-size: 27px;
    text-align: center;
    margin: 10px 0;
}

.section-heading {
    font-family: 'Cherry Bomb One', cursive;
    color: white;
    font-size: 25px;
    text-align: center;
    margin: 25px 0 15px;
}

/* CARDS */

.game-box {
    background: #FFFDF9;
    border: 3px solid white;
    border-radius: 28px;
    padding: 25px;
    text-align: center;
    margin: 20px 0;
    box-shadow: 0 6px 0 #91C8E2;
}

.game-description {
    color: #91A7B7;
    text-align: center;
    font-size: 15px;
    font-weight: 800;
}

/* UPLOAD AREA */

[data-testid="stFileUploader"] {
    background: #FFFDF9;
    border: 3px dashed #FFAFC5;
    border-radius: 25px;
    padding: 18px;
    color: #78A9D5;
}

/* BUTTONS */

.stButton > button {
    font-family: 'Cherry Bomb One', cursive;
    background: #FFE18A;
    color: #8C6B46;
    border: 3px solid white;
    border-radius: 22px;
    font-size: 20px;
    padding: 14px;
    width: 100%;
    box-shadow: 0 5px 0 #EAC76C;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #FFAFC5;
    color: white;
    border-color: white;
    transform: translateY(-2px);
}

/* ANIMAL PHOTOS */

[data-testid="stImage"] img {
    border-radius: 25px;
    border: 5px solid white;
    box-shadow: 0 5px 0 #91C8E2;
}

/* RESULT CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFDF9;
    border: 3px solid #FFB9CC;
    border-radius: 25px;
    padding: 18px;
}

.result-name {
    font-family: 'Cherry Bomb One', cursive;
    color: #78A9D5;
    font-size: 30px;
    text-align: center;
}

/* PROGRESS BAR */

.stProgress > div > div > div > div {
    background-color: #FFB1C7;
}

/* TEXT */

p, label {
    color: #64849B;
    font-family: 'Nunito', sans-serif;
    font-weight: 700;
}

/* FOOTER */

.footer {
    font-family: 'Cherry Bomb One', cursive;
    text-align: center;
    color: white;
    font-size: 17px;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
    WHO'S THAT ANIMAL? 
</div>

<div class="subtitle">
    ✿ A LITTLE ANIMAL IDENTIFIER ✿
</div>
""", unsafe_allow_html=True)
st.markdown("""
<div class="game-box">
    <div class="game-heading">
        Can you guess the animal? 
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-heading">
    Find an Animal
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Choose an animal photo",
    type=["jpg", "jpeg", "png", "webp"]
)
if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)
        image = ImageOps.exif_transpose(image).convert("RGB")

        image_hash = hashlib.md5(
            uploaded_file.getvalue()
        ).hexdigest()

        # Reset when a new image is uploaded

        if st.session_state.image_hash != image_hash:
            st.session_state.image_hash = image_hash
            st.session_state.results = None
            st.session_state.revealed = False

        # Create mystery image

        mystery_image = ImageEnhance.Brightness(
            image
        ).enhance(0.15)

        st.markdown("""
        <div class="game-box">
            <div class="game-heading">
                 WHO'S THAT ANIMAL?
            </div>
            <div class="game-description">
                Hmm... who could it be?
            </div>
        </div>
        """, unsafe_allow_html=True)
        if not st.session_state.revealed:

            st.image(
                mystery_image,
                caption="A mystery animal!",
                width="stretch"
            )

            st.markdown("""
            <div class="game-description">
                Take a guess before the big reveal!
            </div>
            """, unsafe_allow_html=True)

            if st.button("✧ REVEAL THE ANIMAL! ✧"):

                with st.spinner("Let's see who it is..."):

                    try:
                        results = identify_animal(image)

                        st.session_state.results = results
                        st.session_state.revealed = True

                        st.rerun()

                    except Exception as error:
                        st.error("Oops! Something went wrong.")
                        st.caption(str(error))

        else:

            st.markdown("""
            <div class="game-box">
                <div class="game-heading">
                     IT'S...!
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.image(
                image,
                caption="The mystery animal revealed!",
                width="stretch"
            )

            st.markdown("""
            <div class="section-heading">
                YOUR ANIMAL RESULTS
            </div>
            """, unsafe_allow_html=True)

            results = st.session_state.results

            if results:

                for result in results:

                    with st.container(border=True):

                        st.markdown(
                            f'<div class="result-name">'
                            f' {result["name"]}'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"**Scientific name:** "
                            f"*{result['scientific_name']}*"
                        )

                        confidence = max(
                            0.0,
                            min(1.0, float(result["score"]))
                        )

                        st.write("Model confidence score:")

                        st.progress(confidence)

                        st.write(
                            f"**{confidence * 100:.2f}%**"
                        )

            else:

                st.warning(
                    "We couldn't identify this animal. "
                    "Try another photo! "
                )

            st.write("")

            if st.button("♡ PLAY AGAIN ♡"):

                st.session_state.revealed = False
                st.session_state.results = None

                st.rerun()


    except Exception as error:

        st.error("We couldn't open this photo.")
        st.caption(str(error))

st.markdown("""
<div class="footer">
     
    ✿ Thanks for playing! ✿
</div>
""", unsafe_allow_html=True)
