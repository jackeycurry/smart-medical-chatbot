import streamlit as st
from agent.react_agent import ReactAgent
import time

# 标题
st.title("AI 医疗健康咨询助手")
st.caption("⚠️ 本系统仅供参考，不构成医疗建议。如有不适请及时就医。")
st.divider()

if "agent" not in st.session_state:
    st.session_state["agent"] = ReactAgent()

if "message" not in st.session_state:
    st.session_state["message"] = []

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])


# 用户输入提示词
prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user","content": prompt})

    response_messages = []
    with st.spinner("AI 助手正在分析..."):
        res_stream = st.session_state["agent"].execute_stream(prompt)

        def capture(generator, cache_list):

            for chunk in generator:
                cache_list.append(chunk)

                for char in chunk:

                    time.sleep(0.01)
                    yield char

        st.chat_message("assistant").write_stream(capture(res_stream, response_messages))
        st.session_state["message"].append({"role": "assistant","content": response_messages[-1]})
        st.rerun()
