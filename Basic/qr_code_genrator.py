import qrcode

data = input('Enter text or URL: ').strip()
file_type = input('Enter file type: ').strip()
qr = qrcode.QRCode(box_size=10, border=4)
qr.add_data(data)
image = qr.make_image(fill_color='black', black_color='white')
image.save(file_type)

print(f'QR has been saved as {file_type}')
