from __future__ import annotations

import requests
import streamlit as st

from config import (
    AVAILABLE_MODELS,
    DEFAULT_IMAGE_COUNT,
    DEFAULT_IMAGE_GUIDANCE,
    DEFAULT_IMAGE_HEIGHT,
    DEFAULT_IMAGE_NEGATIVE_PROMPT,
    DEFAULT_IMAGE_STEPS,
    DEFAULT_IMAGE_WIDTH,
    IMAGE_SERVICE_API,
)
from image_client import generate_image_via_service
from ollama_client import generate_chat

st.set_page_config(page_title="Local AI Workstation", page_icon="🤖", layout="wide")
st.title("Local AI Workstation")
st.caption("Chat on :8501, DreamShaper image service on :8502")

with st.sidebar:
    st.header("Model")
    model = st.selectbox("Select model", AVAILABLE_MODELS, index=0)

    st.header("Image defaults")
    img_width = st.number_input("Width", min_value=256, max_value=1536, step=64, value=DEFAULT_IMAGE_WIDTH)
    img_height = st.number_input("Height", min_value=256, max_value=1536, step=64, value=DEFAULT_IMAGE_HEIGHT)
    img_steps = st.number_input("Steps", min_value=1, max_value=100, step=1, value=DEFAULT_IMAGE_STEPS)
    img_guidance = st.number_input("Guidance", min_value=1.0, max_value=20.0, step=0.5, value=float(DEFAULT_IMAGE_GUIDANCE))
    img_count = st.number_input("Images", min_value=1, max_value=4, step=1, value=DEFAULT_IMAGE_COUNT)

    st.header("Image service")
    try:
        health = requests.get(f"{IMAGE_SERVICE_API}/health", timeout=5).json()
        st.success(f"Image service: {health.get('status', 'ok')}")
    except Exception:
        st.error("Image service unavailable")

def is_image_request(text: str) -> bool:
    t = text.strip().lower()
    triggers = [
        "/image ",
        "Bild",
        "zeichne",
        "generate an image",
        "create an image",
        "make an image",
        "draw ",
        "render an image",
        "render a picture",
        "create image",
        "generate image",
    ]
    # detect image keywords
    if any(word in t for word in triggers):
        return True

    # detect common typos
    typo_triggers = ["img", "imge", "imag"]
    if any(word in t for word in typo_triggers):
        return True

    return False

def extract_image_prompt(text: str) -> str:
    t = text.strip()
    if t.lower().startswith("/image "):
        return t[7:].strip()
    replacements = [
        "generate an image of",
        "generate an image",
        "create an image of",
        "create an image",
        "make an image of",
        "make an image",
        "create image of",
        "create image",
        "generate image of",
        "generate image",
        "draw",
        "render an image of",
        "render an image",
    ]
    lowered = t.lower()
    for phrase in replacements:
        if lowered.startswith(phrase):
            return t[len(phrase):].strip(" :,-")
    return t

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg.get("kind") == "images":
            st.markdown(msg["content"])
            for url in msg.get("image_urls", []):
                st.image(url, use_container_width=True)
        else:
            st.markdown(msg["content"])

prompt = st.chat_input("Ask anything, or use /image <prompt>")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if is_image_request(prompt):
        image_prompt = extract_image_prompt(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Generating image(s)..."):
                try:
                    result = generate_image_via_service(
                        prompt=image_prompt,
                        negative_prompt=DEFAULT_IMAGE_NEGATIVE_PROMPT,
                        width=int(img_width),
                        height=int(img_height),
                        steps=int(img_steps),
                        guidance_scale=float(img_guidance),
                        count=int(img_count),
                        seed=-1,
                    )
                    urls = result.get("image_urls", [])
                    paths = result.get("paths", [])
                    st.markdown(f"Generated {len(urls)} image(s) for: `{image_prompt}`")
                    for url in urls:
                        st.image(url, use_container_width=True)
                    if paths:
                        st.code("\n".join(paths), language="text")

                    st.session_state.messages.append({
                        "role": "assistant",
                        "kind": "images",
                        "content": f"Generated {len(urls)} image(s) for: `{image_prompt}`",
                        "image_urls": urls,
                    })
                except Exception as e:
                    error_text = f"Image generation failed: {e}"
                    st.error(error_text)
                    st.session_state.messages.append({"role": "assistant", "content": error_text})
    else:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = generate_chat(model=model, user_message=prompt)
                except Exception as e:
                    response = f"Chat failed: {e}"
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
