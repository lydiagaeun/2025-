'''
실행 명령어
uvicorn 1_main:app --reload
'''
from fastapi import FastAPI
import uvicorn, nest_asyncio

app = FastAPI() #app이라는 변수에 다른 사람이 만들어 놓은 것을 넣음

@app.get("/hello") #get으로 사용자의 요청을 받음, 이것이 /hello일
def hello():
    return {"message": "안녕, API!"} #/hello를 받으면 응답이 안녕, API로 옮

@app.post("/echo") #post가 /echo라 오면
def echo(item: dict): #인자를 호춫 받을 수 있응
    return {"you_sent": item} #iteam를 리턴함

# 서버 실행 (백그라운드처럼 돌기 때문에 커널이 안 멈춤)
uvicorn.run(app, host="0.0.0.0", port=8000) #8000번 포트에 api를 실행