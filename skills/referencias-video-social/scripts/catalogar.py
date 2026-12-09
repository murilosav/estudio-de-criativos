#!/usr/bin/env python3
"""Validate downloaded videos and write metadata for an editing workflow."""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
import subprocess


def inspect_video(path):
    process = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
         'stream=width,height,codec_name:format=duration', '-of', 'json', str(path)],
        check=True, capture_output=True, text=True, timeout=30,
    )
    data = json.loads(process.stdout)
    video = data['streams'][0]
    duration = float(data['format']['duration'])
    if duration <= 0 or min(video['width'], video['height']) <= 0:
        raise ValueError(f'Vídeo sem dimensões ou duração válidas: {path.name}')
    with path.open('rb') as video_file:
        digest = file_digest(video_file, 'sha256').hexdigest()
    return dict(
        width=video['width'], height=video['height'], codec=video['codec_name'],
        duration_seconds=round(duration, 3), bytes=path.stat().st_size, sha256=digest,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('origins', type=Path)
    args = parser.parse_args()
    origins = json.loads(args.origins.read_text(encoding='utf-8'))
    clips = []
    fingerprints = set()
    media_dir = (args.project / 'videos').resolve()
    for item in origins['clips']:
        filename = item['file']
        path = (media_dir / filename).resolve()
        if path.parent != media_dir or not path.is_file() or path.suffix.lower() != '.mp4':
            parser.error(f'MP4 ausente ou fora da pasta videos/: {filename}')
        if item['usage'] not in {'reference', 'editable'}:
            parser.error(f'Finalidade inválida: {filename}')
        if not item['source_url'].startswith('https://'):
            parser.error(f'Origem HTTPS ausente: {filename}')
        metadata = inspect_video(path)
        if metadata['sha256'] in fingerprints:
            parser.error(f'Vídeo duplicado: {filename}')
        fingerprints.add(metadata['sha256'])
        clips.append({**item, 'file': f'videos/{filename}', **metadata})

    destination = args.project / 'manifest.json'
    destination.write_text(
        json.dumps({**origins, 'clips': clips}, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8',
    )
    print(f'{len(clips)} vídeos verificados: {destination}')


if __name__ == '__main__':
    main()
