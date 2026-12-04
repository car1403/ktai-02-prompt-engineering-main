# chat.py

from api import call_model
import json

model = "lg"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.
record = []   # 대화 내용을 저장 하는 리스트


def set_record(question, response):
    """ 질문 내용과 답변 내용을 record에 저장합니다. """
    record.append({"question": question, "answer": response})

def chat():
    while True:
        question = input("문의:")
        if question.lower().strip() in ["exit", "quit"]:
            print("종료합니다.")
            break
        INSTRUCTION = "너는 친절한 한국어 선생님이야"
        history = "이전 대화 내용: " + json.dumps(record, ensure_ascii=False)
        prompt = f"{INSTRUCTION} 다음 질문에 대해 한국어로 2줄로 답변해줘  \n 질문: {question} \n {history}"
       
        response = call_model(prompt, provider=model)
        print(f"문의: {question}")
        print(f"답변: {response}")
        set_record(question, response)

if __name__ == "__main__":
    chat()