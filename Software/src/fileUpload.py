import requests

for k in range(100, 102):
    with open('data/control2.htm', 'rb') as f:
        ipAddr = 'http://10.128.1.' + str(k)
        print(ipAddr)
        try:
            print('Sending request')
            r = requests.post(ipAddr + '/doFileUpload', files={'control2.htm': f}, timeout=1)
            print(r)
        except:
            print('No response')

