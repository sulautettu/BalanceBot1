import requests

for k in range(13, 14):
    with open('.pio/build/board1/firmware.bin', 'rb') as f:
        ipAddr = 'http://10.128.0.' + str(k)
        print(ipAddr)
        try:
            print('Sending request')
            r = requests.post(ipAddr + '/doFirmwareUpdate', files={'firmware.bin': f}, timeout=.5)
            print(r)
        except:
            print('No response')

