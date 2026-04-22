import qrcode

def qr_generador(texto, nombre_archivo):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(texto)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(nombre_archivo)
    
input_text = input("Ingrese el texto para generar el código QR: ")
file_name = input("Ingrese el nombre del archivo para guardar el código QR (con extensión .png): ")

qr_generador(input_text, file_name)
print(f"Código QR generado y guardado como {file_name}")