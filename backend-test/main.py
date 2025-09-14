from fastapi import FastAPI

app = FastAPI()

Status = {
    "name":"Puppet in the Dark",
    "artists":"Vivienne",
    "progress":1, # in seconds
    "total":100,
    "cover":"https://p2.music.126.net/-dko7zfAincpBUMX0ar85A==/7960464186308571.jpg"
}

@app.get('/')
def read_status():
    return Status.copy()