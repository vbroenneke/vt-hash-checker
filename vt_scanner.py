import os
import requests
import hashlib
api_key = os.getenv('VT_API_KEY')
if not api_key:
    print('Missing VT_API_KEY')
    exit()
filename = input('Enter filename: ')
try:
    with open(filename, 'rb') as f:
        data = f.read()
        file_hash = hashlib.sha256(data).hexdigest()
        print(file_hash)
except FileNotFoundError:
    print('File not found')
    exit()


url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
headers = {"x-apikey": api_key}
response = requests.get(url, headers=headers, timeout=10)

print(response.status_code)
if response.status_code == 200:
    data = response.json()
    stats = data['data']['attributes']['last_analysis_stats']
    print(f'Malicious: {stats['malicious']} | Undetected: {stats['undetected']}')

elif response.status_code == 404:
    print('Hash not found in VirusTotal database.')