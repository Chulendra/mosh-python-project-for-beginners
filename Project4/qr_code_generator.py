import qrcode

text = input("Enter the text or URL: ").strip()
filename = input("Enter the filename: ").strip()

if filename.endswith(".png") or filename.endswith(".jpg") or filename.endswith(".jpeg"):
    img = qrcode.make(text)
    img.save(filename)
    print("QR Code generated!")
