from urllib.request import urlopen
import segno
import os
from pathlib import Path
home = str(Path.home())
myPath = os.path.join(home,"desktop")

loop = True
while loop:
    contents = input("type what you want to be in your qrcode ")
    name = input("what do you want to call your gif? ")
    url = input("paste in your link ending with .gif ")

    qrcode = segno.make(contents, error='h')
    bg_file = urlopen(url)
    qrcode.to_artistic(background=bg_file, target= (myPath) + "/" + name + '.gif', scale=8)
    print("\n your QR CODE should now be found on your desktop \n")
    tof = input("do you want to create another qr code? \n type 2 to stop the program \n")
    if tof == "2":
        loop = False
        break
