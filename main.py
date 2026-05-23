import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ai_core.brain import NumBrain



app = FastAPI()
brain = NumBrain()

@app.get('/think')
def think(q: str):
    return {"response": brain.think(q)}
