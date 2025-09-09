import os, sys
import requests

APP_VERSION = "1.0.0"
GITHUB_RELEASE_URL = (
    "https://api.github.com/repos/fahmit7213/ahfea-system/releases/latest"
)

def check_update():
    try:
        resp = requests.get(GITHUB_RELEASE_URL)
        data = resp.json()
        latest = data.get("tag_name")
        if latest and latest != APP_VERSION:
            print(f"Update available: {latest}")
            asset = data.get("assets", [])[0]
            download_url = asset.get("browser_download_url")
            r = requests.get(download_url)
            with open("update.exe", "wb") as f:
                f.write(r.content)
            print("Downloaded update.exe. Close the app and run it to install the new version.")
            sys.exit(0)
        else:
            print("You are on the latest version.")
    except Exception as e:
        print("Error checking for updates:", e)

def main():
    print(f"AHFEA System v{APP_VERSION}")
    check_update()
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
