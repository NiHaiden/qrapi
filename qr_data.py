from pydantic import BaseModel


class QRData(BaseModel):
    data: str