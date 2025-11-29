import io
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import uvicorn
import qrcode

from qr_data import QRData
app = FastAPI(
    title="QR-Code API", 
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the QR-Code API!"}

@app.post("/qr/generate")
async def generate_qr(qr_data: QRData):    
    qr_img = qrcode.make(qr_data.data)
    raw_img_data = qr_img.get_image()
    buf = io.BytesIO()
    raw_img_data.save(buf, format='PNG')
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
