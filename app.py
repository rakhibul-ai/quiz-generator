import streamlit as st
from PIL import Image
from api_calling import note_generator, quiz_generator

# ---------------- UI HEADER ----------------
st.title("📘🤖 AI Note & Quiz Generator")
st.subheader("Upload up to 3 images to generate notes and quizzes")
st.divider()

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("⚙️ Controls")

    images = st.file_uploader(
        "Upload images (max 3)",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True
    )

    selected_level = st.selectbox(
        "Select difficulty level",
        ("Easy", "Medium", "Hard"),
        index=None
    )

    pressed = st.button("🚀 Generate with AI", type="primary")

    # ---------------- IMAGE PREVIEW ----------------
    pil_images = []

    if images:
        if len(images) > 3:
            st.error("❌ You can upload maximum 3 images only")
        else:
            st.subheader("Uploaded Images")

            pil_images = [
                Image.open(img).convert("RGB").resize((512, 512))
                for img in images
            ]

            cols = st.columns(len(pil_images))

            for i, img in enumerate(pil_images):
                with cols[i]:
                    st.image(img, use_container_width=True)

# ---------------- MAIN LOGIC ----------------
if pressed:

    if not images or len(images) == 0:
        st.error("❌ Please upload at least one image")
        st.stop()

    if not selected_level:
        st.error("❌ Please select difficulty level")
        st.stop()

    if len(images) > 3:
        st.error("❌ Maximum 3 images allowed")
        st.stop()

    # ---------------- NOTE GENERATION ----------------
    st.container(border=True)
    st.subheader("📝 Generated Notes")

    try:
        with st.spinner("AI is generating notes..."):
            notes = note_generator(pil_images)
            st.markdown(notes)

             # ✅ DOWNLOAD BUTTON
        st.download_button(
            label="⬇️ Download Notes",
            data=notes,
            file_name="notes.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Failed to generate notes: {e}")

    # ---------------- QUIZ GENERATION ----------------
    st.container(border=True)
    st.subheader(f"🧠 {selected_level} Level Quiz")

    try:
        with st.spinner("AI is creating quizzes..."):
            quizzes = quiz_generator(selected_level, pil_images)
            st.markdown(quizzes)

    except Exception as e:
        st.error(f"Failed to generate quizzes: {e}")