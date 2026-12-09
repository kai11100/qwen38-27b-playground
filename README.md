# Qwen3.8-27B Playground

A Streamlit chat front end for [`Kai11100/Qwen3.8-27B`](https://huggingface.co/Kai11100/Qwen3.8-27B).

## Deploy free UI hosting

1. Create a **public GitHub repository** and upload `app.py`, `requirements.txt`, and this README.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
3. Choose **Create app**, select your repository, branch, and `app.py`.
4. In the app's settings, add a secret:
   ```toml
   HF_TOKEN = "hf_your_token_here"
   ```
5. Deploy.

Never commit your Hugging Face token to GitHub or put it in `app.py`.

## Important: hosting vs inference

Streamlit Community Cloud hosts the website; it does not provide the GPU needed to load a 27B model.
The app calls Hugging Face InferenceClient using the model ID above. This only works if an inference
provider currently serves this model for your account. Otherwise, configure a compatible hosted
inference endpoint and update the app to call that endpoint. Provider availability and usage charges
can change; check pricing before enabling paid inference.
