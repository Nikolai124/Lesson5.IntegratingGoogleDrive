import argparse


from os import walk
from Google import Create_Service

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']


def main():
    parser = argparse.ArgumentParser(description="Программа разделяет ссылку")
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
    permisson = {
        "type": "anyone",
        "role": "reader"
    }
    for root, dirs, files in walk('Google'):
        for filename in files:
            response_permisson = service.permissions().create(fileId=existing_files[filename],body=permisson).execute()
            response_share_link = service.files().get(fileId=existing_files[filename], fields='webViewLink').execute()
            print(f"Ссылка: {response_share_link['webViewLink']}")


if __name__ == "__main__":
    main()