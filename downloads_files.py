import io
import argparse


from os import walk, path
from googleapiclient.http import MediaIoBaseDownload
from Google import Create_Service

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']


def main():
    parser = argparse.ArgumentParser(description="Программа скачивает файлы")
    parser.add_argument("-f", "--folder_id", help="Введите id папки", required=True)
    parser.add_argument("-q", "--quantity_files", help="Введите количество файлов", required=True)
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    results = service.files().list(
        pageSize="{args.quantity_files}",
        fields="files(id, name)",
        q="{args.folder_id}in parents"
    ).execute()
    existing_files = {item['name']: item['id'] for item in results.get('files', [])}
    for root, dirs, files in walk('Google'):
        for filename in files:
            request = service.files().get_media(fileId=existing_files[filename])
            fh = io.BytesIO()
            downloader = MediaIoBaseDownload(fh, request)
            done = False
            while not done:
                status, done = downloader.next_chunk()
                print("Download %d%%." % int(status.progress() * 100))
            fh.seek(0)
            with open(f'Download/{filename}', "wb") as file:
                file.write(fh.read())


if __name__ == "__main__":
    main()