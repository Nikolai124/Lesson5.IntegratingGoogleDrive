import argparse


from os import walk, path
from googleapiclient.http import MediaFileUpload
from Google import Create_Service

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']


def main():
    parser = argparse.ArgumentParser(description="Программа загружает файлы")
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
            file_path = path.join(root, filename)
            file_metadata = {
                'name': filename,
                'parents': ['1Guc30IHNkzytUDj_yE45IPvG9dsMK2rD']
            }
            media = MediaFileUpload(file_path, mimetype='application/x-python-code', resumable=True)
            if filename not in existing_files:
                service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id'
                ).execute()
                print(f"Загружен: {filename}")
            else:
                service.files().update(fileId=existing_files[filename],media_body=media).execute()
                print(f"Обновлён: {filename}")


if __name__ == "__main__":
    main()