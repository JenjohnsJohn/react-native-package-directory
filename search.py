import json
from pathlib import Path
import sys
from urllib.parse import urlparse

def search(term):
    data = json.loads(Path(__file__).with_name('resources.json').read_text())
    return [r for r in data if term.casefold() in (r['name']+' '+r['reason']).casefold()]

if __name__ == '__main__':
    rows = search(' '.join(sys.argv[1:]))
    for row in rows:
        print(row['name'], row['url'], row['reason'], sep=' — ')
