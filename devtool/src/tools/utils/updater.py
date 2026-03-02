import json
import requests
import tkinter as tk

from tkinter import messagebox
from pathlib import Path
from packaging.version import parse

VERSION_URL = "https://raw.githubusercontent.com/CodingNShit/version-test/refs/heads/main/version.json"

def get_local_version():
    base_dir = Path(__file__).resolve().parent
    version_file = (base_dir / ".." / ".." / ".." / "version.json").resolve()

    with open(version_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    version = data.get("version")

    return version

def get_remote_version(local_version):
    remote_version = requests.get(VERSION_URL, timeout=10).json()

    if parse(remote_version["version"]) > parse(local_version):
        prompt_update()

    return remote_version

def prompt_update():
    notice = tk.Tk()
    notice.withdraw()
    
    result = messagebox.askyesno(
        "Project Toolkit",
        "A new version of the Automation script is available.\n\n"
        "Updating will apply the latest features and improvements.\n"
        "Do you want to update now?"
    )

    if result:
        print("true")
    else:
        print("false")

if __name__ == "__main__":
    get_remote_version(get_local_version())