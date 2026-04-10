import urllib.parse, urllib.request, sys

url = 'http://127.0.0.1:5000/login'
data = urllib.parse.urlencode({'username':'faculty1', 'password':'faculty123'}).encode()
req = urllib.request.Request(url, data=data, method='POST')
opener = urllib.request.build_opener()
resp = opener.open(req)
print('HTTP status:', resp.getcode())
print('Final URL:', resp.geturl())
body = resp.read()
print('Body length:', len(body))
print('\n--- HTML snippet (first 600 chars) ---')
print(body.decode('utf-8', errors='replace')[:600])
