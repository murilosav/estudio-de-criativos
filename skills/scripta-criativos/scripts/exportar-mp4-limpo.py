#!/usr/bin/env python3
"""Revise e empacote os MP4s SDR do SCRIPTA sem tags de autoria ou edição."""

import argparse
import json
import re
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

IDENTIFIER = re.compile(rb"(?i)(?:Lav[cf]\d{2}\.\d+\.\d+|x26[45] - core|h264_videotoolbox|SCRIPTA)")
FORMAT_TAGS = {"major_brand", "minor_version", "compatible_brands"}
STREAM_TAGS = {"language": "und", "handler_name": ("VideoHandler", "SoundHandler"), "vendor_id": "[0][0][0][0]"}


def probe(path):
    output = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:format_tags:stream=codec_name,codec_type,width,height:stream_tags",
        "-of", "json", str(path),
    ])
    return json.loads(output)


def verify(before, after):
    streams = lambda result: [
        {key: stream.get(key) for key in ("codec_type", "codec_name", "width", "height")}
        for stream in result["streams"]
    ]
    if streams(before) != streams(after):
        raise ValueError("A exportação alterou as trilhas, codecs ou resolução.")
    if abs(float(before["format"]["duration"]) - float(after["format"]["duration"])) > 0.05:
        raise ValueError("A exportação alterou a duração do vídeo.")
    extra = after["format"].get("tags", {}).keys() - FORMAT_TAGS
    if extra:
        raise ValueError(f"Tags inesperadas no contêiner: {', '.join(sorted(extra))}")
    for stream in after["streams"]:
        for key, value in stream.get("tags", {}).items():
            allowed = STREAM_TAGS.get(key)
            if (isinstance(allowed, tuple) and value in allowed) or allowed == value:
                continue
            raise ValueError(f"Tag inesperada na trilha: {key}={value}")


def encoder_identifiers(file):
    suffix = b""
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            data = suffix + block
            if IDENTIFIER.search(data):
                return True
            suffix = data[-80:]
    return False


def export(source, output):
    before = probe(source)
    if [s.get("codec_name") for s in before["streams"]] != ["h264", "aac"]:
        raise ValueError("Esperado MP4 SDR do SCRIPTA com vídeo H.264 e áudio AAC.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="mp4-limpo-", dir=output.parent) as scratch:
        staged = Path(scratch) / "final.mp4"
        args = [
            "ffmpeg", "-nostdin", "-v", "error", "-i", str(source),
            "-map", "0:v:0", "-map", "0:a:0", "-map_metadata", "-1", "-map_chapters", "-1",
            "-map_metadata:s:v", "-1", "-map_metadata:s:a", "-1",
            "-metadata", "encoder=", "-metadata:s:v", "encoder=",
            "-metadata:s:v:0", "handler_name=VideoHandler", "-metadata:s:a:0", "handler_name=SoundHandler",
            "-fflags", "+bitexact", "-c", "copy", "-bsf:v", "filter_units=remove_types=6",
            "-movflags", "+faststart",
        ]
        subprocess.run([*args, str(staged)], check=True)
        if encoder_identifiers(staged):
            recoded = staged.with_name("final-limpo.mp4")
            subprocess.run([
                *args, "-c:a", "aac", "-b:a", "320k", "-flags:a", "+bitexact", str(recoded),
            ], check=True)
            recoded.replace(staged)
            if encoder_identifiers(staged):
                raise ValueError("Assinatura textual de software permanece no fluxo de mídia.")
        after = probe(staged)
        verify(before, after)
        staged.replace(output)
    return after


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="Pode ser o mesmo caminho para substituir após validação.")
    args = parser.parse_args()
    print(json.dumps(export(args.input.resolve(), args.output.resolve()), indent=2))
