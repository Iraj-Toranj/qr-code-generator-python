import qrcode
import os
from urllib.parse import urlparse

def is_valid_url(url):
    parsed = urlparse(url)
    return all([parsed.scheme, parsed.netloc])

def generate_qr(data, file_path):
    qr = qrcode.QRCode(
        version=None,
        box_size=10,
        border=5
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_path)

def main():

    while True:
        print("\n=== QR CODE GENERATOR ===")
        print("1. Generate QR")
        print("2. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":

            url = input("Enter your URL: ").strip()

            if not url:
                print("Error: URL cannot be empty.")
                continue

            if not is_valid_url(url):
                print("Error: Invalid URL. (example: https://example.com)")
                continue


            save_path = input("Enter save path (leave empty for default 'output'): ").strip()

            if not save_path:
                save_path = "output"

            os.makedirs(save_path, exist_ok=True)

            
            while True:
                file_name = input("Enter file name (without extension): ").strip()
                if not file_name:
                    file_name = "qrcode"

                
                file_format = input("Choose format (png/jpg) [default: png]: ").strip().lower()
                if file_format not in ["png", "jpg", ""]:
                    print("Invalid format. Choose png or jpg.")
                    continue

                if not file_format:
                    file_format = "png"

                file_path = os.path.join(save_path, f"{file_name}.{file_format}")

                if os.path.exists(file_path):
                    print("⚠️ File already exists! Choose another name.")
                else:
                    break

            try:
                generate_qr(url, file_path)
                print(f"\nQR code created successfully!")
                print(f"Saved at: {os.path.abspath(file_path)}")
            except Exception as e:
                print(f"Something went wrong: {e}")

        elif choice == "2":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()