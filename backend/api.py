import io
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

app = FastAPI(title="AI Plant Identifier")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def ai_identify_plant(image: Image.Image):
    width, height = image.size
    mode = image.mode
    if width > 500 and height > 500:
        return "Mango Tree", "A tropical fruit-bearing tree known for its sweet and juicy mangoes."
    elif mode == "L":
        return "Cactus", "A succulent plant adapted to hot and dry environments."
    else:
        return "Rose", "A flowering plant known for its fragrant blooms and beauty."

@app.post("/identify")
async def identify(file: UploadFile = File(...)):
    try:
        content = await file.read()
        image = Image.open(io.BytesIO(content))
        name, description = ai_identify_plant(image)
        return {"plant_name": name, "description": description}
    except Exception as e:
        return {"error": str(e)}
