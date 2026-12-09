import os
import streamlit as st
from huggingface_hub import InferenceClient

MODEL_ID = os.getenv("MODEL_ID", "Kai11100/Qwen3.8-27B")

st.set_page_config(page_title="Qwen3.8-27B Playground", page_icon="🧠", layout="centered")
st.title("🧠 Qwen3.8-27B Playground")
st.caption(f"Chat demo for {MODEL_ID}")

with st.sidebar:
    st.header("Generation settings")
    temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.05)
    max_tokens = st.slider("Max new tokens", 64, 2048, 768, 64)
    st.divider()
    st.markdown("**Model**")
    st.code(MODEL_ID)
    st.caption("The app is hosted separately from the model. Model inference needs a provider or endpoint that supports this repository.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Message Qwen…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        try:
            token = st.secrets.get("HF_TOKEN", os.getenv("HF_TOKEN", ""))
            if not token:
                raise RuntimeError(
                    "Add HF_TOKEN in your Streamlit app settings under Secrets. "
                    "Never put the token directly in app.py."
                )

            client = InferenceClient(model=MODEL_ID, token=token)
            response = client.chat_completion(
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            answer = response.choices[0].message.content or ""
            placeholder.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as exc:
            message = (
                f"**Could not get a model response.**\n\n{exc}\n\n"
                "This free app host only runs the chat website. The model itself still needs "
                "an inference provider or a running GPU endpoint. If this model is not enabled "
                "on your Hugging Face inference provider, a compatible endpoint must be configured."
            )
            placeholder.error(message)

if st.session_state.messages:
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
