from api import call_model
from checks import check_json  
import json

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """서울의 숙소 알려줘"""
instructions =f"""
{question}


"""

answer = call_model(question, 
                    instructions=instructions, 
                    version="예제", provider=provider)
print(answer)
