import urllib.request

def fetch(path):
    url = f'http://127.0.0.1:5000{path}'
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            body = r.read(1000).decode('utf-8', errors='replace')
            print(f'{path} -> {r.status} | {len(body)} bytes')
            print(body[:400])
    except Exception as e:
        print(f'{path} -> ERROR: {e}')

if __name__ == '__main__':
    for p in ['/', '/login', '/admin', '/student', '/analytics', '/objectives']:
        fetch(p)
