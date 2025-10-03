# 1:Simple Qr code generator
# import qrcode as qr
# image = qr.make("https://youtu.be/FOGRHBp6lvM?si=hF2vGE-U9vZkbZmB")
# image.save("QRcode_youtube.png")


# 2:Modification in qr code

import qrcode
from PIL import Image

qr=qrcode.QRCode(version =1,
                    error_correction=qrcode.constants.ERROR_CORRECT_H,
                    box_size= 10,
                    border=4
                )
qr.add_data("https://google.com")
qr.make(fit=True)
img =qr.make_image(fill_color= "yellow",back_color="green")
img.save("Google_QR.png")



# Example

# import qrcode as qr
# image =qr.make("C:/Users/avantika/Desktop/sadi/photo-1")
# image.save("image.png")




