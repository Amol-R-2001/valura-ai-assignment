from fastapi import FastAPI
from sse_starlette.sse import EventSourceResponse

from src.router import route   # ✅ import

app = FastAPI()


@app.get("/query")
async def query(q: str):

    async def event_generator():
        try:
            print("API HIT")

            # STEP 1
            yield {"data": "Starting..."}

            # STEP 2
            yield {"data": "Routing..."}

            # ✅ IMPORTANT FIX — only ONE argument
            response = route(q)

            print("ROUTER RESPONSE:", response)

            # STEP 3: send result
            yield {"data": str(response)}

            yield {"data": "[DONE]"}

        except Exception as e:
            yield {"data": f"ERROR: {str(e)}"}

    return EventSourceResponse(event_generator())