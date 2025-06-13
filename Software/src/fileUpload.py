import requests
from os import listdir
from os.path import isfile, join

# Next steps: make a list of files to be upload
# Make a list of IPs to upload to

filePath = 'data/'
fileNames = [f for f in listdir(filePath) if isfile(join(filePath, f))]
fileNames = ['workshop.htm', 'tuneSpeed.htm']
# fileNames = ['icon_steer_small.png', 'icon_steer_large.png']
# fileNames = ['control2.htm']
fileNames = ['name.htm','scripts.js', 'workshop.htm']
# fileNames = ['scripts.js']

# fileNames.pop(0) # Don't upload ace.js, slow...

for k in range(13, 14):
    ipAddr = 'http://10.128.0.' + str(k)
    print(ipAddr)

    for fileName in fileNames:
        fileNameFull = join(filePath, fileName)
        print('Uploading file: %s' % fileNameFull)
        with open(fileNameFull, 'rb') as f:
            try:
                print('Sending request')
                r = requests.post(ipAddr + '/doFileUpload', files={fileName: f}, timeout=5)
                print(r)

            except:
                print('No response')

