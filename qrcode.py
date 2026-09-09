from urllib.request import urlopen
import segno

contents = input("type what you want to be in your qrcode")
name = input("what do you want to call your gif?")
url = input("paste in your link ending with .gif")

qrcode = segno.make(contents, error='h')
bg_file = urlopen(url)
qrcode.to_artistic(background=bg_file, target= name + '.gif', scale=8)
print("done")