import requests

for k in range(99, 103):
    with open('.pio/build/board1/firmware.bin', 'rb') as f:
        ipAddr = 'http://10.128.1.' + str(k)
        print(ipAddr)
        try:
            print('Sending request')
            r = requests.post(ipAddr + '/doFirmwareUpdate', files={'firmware.bin': f}, timeout=.5)
            print(r)
        except:
            print('No response')

