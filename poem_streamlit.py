from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
# from dotenv import load_dotenv
import streamlit as st
import os
# api 키 가져오기
# load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

#모델 생성
model = init_chat_model(
    "gpt-5.5",
    timeout=120,# 요청 제한시간 
    max_completion_tokens=1000, #생성 최대 토큰 수
    max_retries=6,  # 재시도횟수
    api_key = api_key
)

#prompt
prompt = ChatPromptTemplate.from_messages(
  [
    ('system',"You are a helpful assistant"),
    ('user','{input}')
  ]
)
st.title("_AI 시인_ :sunglasses:")
title = st.text_input("시의 주제를 입력하세요", "비")
st.write("시의 주제 ", title)

if st.button("시 작성"):
  with st.spinner("Wait for it..."):
    chain = prompt | model | StrOutputParser()
    response = chain.invoke({"input":title+" 에 대해 시를 작성해줘."})
    st.write(response)
