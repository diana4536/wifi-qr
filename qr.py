import qrcode
from PIL import Image
import os

def generate_wifi_qr(ssid, password, encryption="WPA", filename="wifi_qr.png"):
    # Формат: WIFI:S:<SSID>;T:<WPA/WEP/nopass>;P:<password>;;
    data = f"WIFI:S:{ssid};T:{encryption};P:{password};;"
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    return filename

def main():
    print("Генератор QR-кода для Wi-Fi")
    ssid = input("SSID (имя сети): ").strip()
    if not ssid:
        print("Ошибка: SSID обязателен.")
        return
    
    password = input("Пароль (оставьте пустым, если сеть открытая): ").strip()
    enc = "nopass"
    if password:
        enc_input = input("Тип шифрования [WPA/WEP/nopass] (по умолчанию WPA): ").strip()
        enc = enc_input.upper() if enc_input else "WPA"
        if enc not in ["WPA", "WEP", "NOPASS"]:
            enc = "WPA"
    
    filename = input("Имя файла (по умолчанию wifi_qr.png): ").strip()
    if not filename:
        filename = "wifi_qr.png"
    elif not filename.endswith(".png"):
        filename += ".png"
    
    try:
        saved_file = generate_wifi_qr(ssid, password, enc, filename)
        print(f"QR-код сохранён: {saved_file}")
        print("Отсканируйте его камерой телефона для подключения!")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
