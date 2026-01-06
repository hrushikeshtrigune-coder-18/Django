import requests as req

result=req.get('https://www.google.com')
print(result.text)

