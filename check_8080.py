import urllib.request

url = 'http://127.0.0.1:8080/login'
try:
    r = urllib.request.urlopen(url, timeout=5)
    body = r.read(800).decode('utf-8', errors='replace')
    print('OK', r.status)
    print('Bytes:', len(body))
    print('\n--- snippet ---\n')
    print(body[:800])
except Exception as e:
    print('ERROR', repr(e))
