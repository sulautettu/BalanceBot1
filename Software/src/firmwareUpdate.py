import requests

for k in range(15, 20):
    with open('.pio/build/board1/firmware.bin', 'rb') as f:
        ipAddr = 'http://10.128.0.' + str(k)
        print(ipAddr)
        try:
            print('Sending request')
            r = requests.post(ipAddr + '/doUpdate', files={'firmware.bin': f}, timeout=1)
        except:
            print('')

