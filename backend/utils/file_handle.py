import os
from fastapi import UploadFile

async def save_upload_file(file:UploadFile, upload_dir: str)->str:
    file_path = os.path.join(upload_dir,file.filename)

    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    return file_path