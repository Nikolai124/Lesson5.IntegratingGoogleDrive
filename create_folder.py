import argparse


from Google import Create_Service


CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']


def main():
    parser = argparse.ArgumentParser(description="Программа создаёт папку")
    parser.add_argument("-f", "--folder_id", help="Введите id папки", required=True)
    parser.add_argument("-n", "--name_folder", help="Введите название папки", required=True)
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    file_metadata = {
        'name': "{args.name_folder}",
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': ["{args.folder_id}"]
    }
    results = service.files().execute()


if __name__ == "__main__":
    main()