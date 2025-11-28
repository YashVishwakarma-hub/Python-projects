import qrcode

url = input("Enter your URL =").strip()
file_path = "C:\\Users\\ayush\\Dropbox\\python code\\pdf Read\\pdf Read\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path);