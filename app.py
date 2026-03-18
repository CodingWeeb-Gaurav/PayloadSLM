import streamlit as st
import time

from config import APIS
from storage import FieldStorage
from prompts import build_system_prompt
from model import SLMModel
from router import ToolRouter
from langchain_core.messages import SystemMessage

st.set_page_config(layout="wide")

st.title("Payload SLM API Collector")

# --------------------
# MODEL SELECTION
# --------------------

MODEL_OPTIONS = [
    "phi3:mini",
    "gemma:2b",
    "qwen2.5:1.5b",
    "mistral",
    "gemma:7b",
    "qwen2.5:4b",
    "qwen2.5:7b"
]

model_name = st.selectbox("Select Model", MODEL_OPTIONS)

# --------------------
# API SELECTION
# --------------------

api = st.selectbox("Select API", list(APIS.keys()))

# --------------------
# SAMPLE CHAT
# --------------------

st.subheader("Sample Test Conversation (Copy Paste)")

sample_chat = """I wanted to get a Philips 350W Water heater
I Am Gaurav, the price of the product is 6600, you can contact me at 8299862157 or gkg1109@gmail.com
phone: +918299862157, i want to order 5 of these at Sector 12, New York"""

st.code(sample_chat)

# --------------------
# SESSION STATE
# --------------------

if (
    "storage" not in st.session_state
    or st.session_state.get("api") != api
    or st.session_state.get("model_name") != model_name
):

    fields = APIS[api]

    st.session_state.api = api
    st.session_state.model_name = model_name

    st.session_state.storage = FieldStorage(fields)
    st.session_state.model = SLMModel(model_name=model_name)

    prompt = build_system_prompt(fields, st.session_state.storage.get_data())
    st.session_state.model.reset_with_prompt(prompt)

    st.session_state.router = ToolRouter(st.session_state.storage, api)
    st.session_state.chat_history = []

storage = st.session_state.storage
model = st.session_state.model
router = st.session_state.router

# --------------------
# MAIN LAYOUT
# --------------------

col_chat, col_fields = st.columns([7, 3])

# --------------------
# CHAT WINDOW
# --------------------

with col_chat:

    st.subheader("Chat")

    for msg in st.session_state.chat_history:
        st.write(msg)

    user_input = st.chat_input("Type message")

    if user_input:

        st.session_state.chat_history.append(f"User: {user_input}")

        # ✅ Update prompt WITHOUT resetting conversation
        prompt = build_system_prompt(APIS[api], storage.get_data())
        model.update_system_prompt(prompt)

        placeholder = st.empty()

        # --------------------
        # LATENCY TRACKING
        # --------------------

        start_time = time.time()
        first_token_time = None

        streamed_text = ""

        for token in model.stream(user_input):

            if first_token_time is None:
                first_token_time = time.time()

            streamed_text += token
            placeholder.write(streamed_text)

        end_time = time.time()

        first_token_delay = round(first_token_time - start_time, 2)
        total_time = round(end_time - start_time, 2)

        st.info(f"⚡ First token: {first_token_delay}s | 🧠 Total: {total_time}s")

        parsed = model.parse_last()

        # --------------------
        # FIELD GUARD
        # --------------------

        parsed_fields = parsed.get("fields", {})
        clean_fields = {}

        current_data = storage.get_data()

        for k, v in parsed_fields.items():
            if current_data.get(k) is None:
                clean_fields[k] = v

        router.handle_fields(clean_fields)

        # --------------------
        # API EXECUTION
        # --------------------

        api_result = router.maybe_execute_api()

        if api_result:
            st.success(f"API Executed: {api_result}")

        reply = parsed.get("reply", "")

        st.session_state.chat_history.append(f"Assistant: {reply}")

# --------------------
# FIELD STORAGE
# --------------------

with col_fields:

    st.subheader("Field Storage")

    data = storage.get_data()

    for k, v in data.items():

        if v is not None:
            st.success(f"{k} : {v}")
        else:
            st.warning(f"{k} : missing")

# --------------------
# LOGS
# --------------------

st.divider()

st.subheader("SLM Logs")

for log in model.get_logs():
    st.code(log)