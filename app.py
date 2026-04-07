from fastapi import FastAPI
from my_env import DevOpsEnv, DevOpsAction

app = FastAPI()

env = DevOpsEnv()

@app.get("/")
def home():
    return {"message": "DevOps OpenEnv Running"}

@app.post("/reset")
def reset():
    res = env.reset()
    return {"observation": str(res.observation)}

@app.post("/step")
def step(action: str, service: str = None):
    act = DevOpsAction(action=action, service=service)
    res = env.step(act)

    return {
        "reward": res.reward,
        "done": res.done,
        "observation": str(res.observation)
    }