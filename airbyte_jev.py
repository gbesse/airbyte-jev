"""Airbyte Protocol JSONL transform, suitable for a stream pipeline sidecar."""
import argparse
import json
import sys
from jev_common import JevClient

def transform(lines, out, *, field, question, threshold=0.8, client=None):
    client = client or JevClient(question, threshold=threshold)
    for line in lines:
        if not line.strip():
            continue
        if len(line) > 1_000_000 or len(line.encode("utf-8")) > 1_000_000:
            raise ValueError("Ligne trop longue / Line too long / Línea demasiado larga")
        message = json.loads(line)
        if not isinstance(message, dict):
            raise ValueError("Objet JSON requis / JSON object required / Se requiere objeto JSON")
        if message.get('type') == 'RECORD':
            data = message['record']['data']
            if not isinstance(data, dict):
                raise ValueError('RECORD data must be an object')
            if any(name in data for name in ('jev_route', 'jev_probability', 'jev_state_sha256')):
                raise ValueError('Jev fields already exist')
            result = client.decide(data.get(field))
            data.update({'jev_route': result['route'], 'jev_probability': result['probability'],
                         'jev_state_sha256': result['state_sha256']})
        out.write(json.dumps(message, ensure_ascii=False, separators=(',', ':')) + '\n')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--field', required=True)
    parser.add_argument('--question', required=True)
    parser.add_argument('--threshold', type=float, default=0.8)
    args = parser.parse_args()
    transform(sys.stdin, sys.stdout, field=args.field, question=args.question, threshold=args.threshold)

if __name__ == '__main__':
    main()
