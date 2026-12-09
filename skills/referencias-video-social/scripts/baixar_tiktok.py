#!/usr/bin/env python3
"""Download a public TikTok MP4 from its playback formats."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess

POST_URL = re.compile(r"https://www\.tiktok\.com/@[\w.-]+/video/[0-9]+/?")
PLAYBACK_FORMAT = "best[ext=mp4][format_id!^=download][format_note!*=?watermarked]"
FORMAT_SELECTOR = f"{PLAYBACK_FORMAT}[vcodec=h264]/{PLAYBACK_FORMAT}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL pública e canônica do vídeo")
    parser.add_argument("output", type=Path, help="Caminho do novo arquivo MP4")
    args = parser.parse_args()
    url = args.url.split("?", 1)[0]
    if not POST_URL.fullmatch(url):
        parser.error("use o link canônico https://www.tiktok.com/@autor/video/ID")
    if args.output.suffix.lower() != ".mp4" or args.output.exists():
        parser.error("informe um caminho .mp4 que ainda não existe")
    downloader = shutil.which("yt-dlp")
    if not downloader:
        parser.error("instale yt-dlp e deixe-o disponível no PATH")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([
        downloader, "--ignore-config", "--no-update", "--no-playlist",
        "--no-overwrites", "--socket-timeout", "15", "--retries", "1",
        "--format", FORMAT_SELECTOR, "--output", str(args.output.resolve()).replace("%", "%%"),
        "--", url,
    ], check=False)
    if result.returncode or not args.output.is_file():
        parser.exit(1, "Download da versão de reprodução indisponível. Registre o link como referência.\n")


if __name__ == "__main__":
    main()
