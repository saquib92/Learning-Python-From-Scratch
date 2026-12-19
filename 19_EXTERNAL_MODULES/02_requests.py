import requests

r = requests.get('https://api.github.com/users/saquib')

print(r.text)

with open('saquib.json', 'w') as f:
    f.write(r.text)
