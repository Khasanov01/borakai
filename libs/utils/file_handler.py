from fastapi import HTTPException, UploadFile, status
from libs.utils.error_handler import DETAIL
from libs.config import ALLOWED_MIME_TYPES, UPLOAD_DIR
import os
import uuid
import shutil
async def UPLOADER(file : UploadFile, folder : str)-> str:
      #step 1 : Check image existence
      if not file.filename:
            raise HTTPException(
                  status_code=status.HTTP_400_BAD_REQUEST,
                  detail=DETAIL.FILE_NOT_PROVIDED
            )
      #step 2 : Validate mime types
      if file.content_type not in ALLOWED_MIME_TYPES:
             raise HTTPException(
                   status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                   detail=f"Invalid image format. Use allowed fomats : {ALLOWED_MIME_TYPES}"
             )
                
      #step 3 : Ensure folder existence
      target_dir= os.path.join(UPLOAD_DIR, folder)
      print(target_dir)
      os.makedirs(target_dir, exist_ok=True)
      #step 4 : create unique file name
      extension=os.path.splitext(file.filename)[1].lower()
      random_name=uuid.uuid4()
      filename=f"{random_name}{extension}"
      print("random_name", random_name)
      print("filename:", filename)
      #step 5 : save image file on server
      file_path= os.path.join(target_dir, filename)
      with open(file_path, "wb") as buffer:
         shutil.copyfileobj(file.file, buffer)          
      image_path= file_path.replace("\\", "/")
      print("image_path:", image_path)

      return image_path
