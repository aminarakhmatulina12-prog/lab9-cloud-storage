import os
import boto3
from dotenv import load_dotenv
from botocore.config import Config

load_dotenv()

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("STORAGE_ENDPOINT"),
    aws_access_key_id=os.getenv("STORAGE_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("STORAGE_SECRET_KEY"),
    region_name=os.getenv("STORAGE_REGION"),
    config=Config(
        signature_version="s3v4",
        s3={"addressing_style": "path"}
    )
)

bucket = os.getenv("STORAGE_BUCKET")

# Создание тестового файла
with open("test.txt", "w", encoding="utf-8") as file:
    file.write("Cloud storage laboratory work")

# Загрузка в облако
s3.upload_file("test.txt", bucket, "lab9/test.txt")
print("Файл загружен!")

# Скачивание из облака
s3.download_file(bucket, "lab9/test.txt", "downloaded_test.txt")
print("Файл скачан!")
