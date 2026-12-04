# chat.py

from api import call_model
import json

model = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.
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
        INSTRUCTION = """
        당신은 분류 전문가 입니다.
        음식, 식당, 맛집을 묻는 질문은 [음식]으로 분류하세요.
        숙박, 호텔, 모텔, 게스트하우스를 묻는 질문은 [숙박]으로 분류하세요.
        답변은 반드시 [음식] 또는 [숙박]으로만 하세요.
        """
        history = "이전 대화 내용: " + json.dumps(record, ensure_ascii=False)
        prompt = f"{INSTRUCTION} 다음 질문에 대해서 [음식] 또는 [숙박]으로 분류해주세요. \n 질문: {question} \n {history}"
       
        response = call_model(prompt, provider=model)

        if response == "[음식]":
            response = call_model(prompt, provider="lg")
        if response == "[숙박]":
            response = call_model(prompt, provider="gemini")

        print(f"답변: {response}")
        set_record(question, response)

if __name__ == "__main__":
    chat()