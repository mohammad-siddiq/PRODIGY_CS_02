from PIL import Image

def encrypt_image(image_path, key):
    image = Image.open(image_path)
    image = image.convert("RGB")  # ensure no alpha channel
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Encrypt each RGB channel
            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    image.save("encrypted_image.png")
    print("Encrypted image saved as encrypted_image.png")


def decrypt_image(image_path, key):
    image = Image.open(image_path)
    image = image.convert("RGB")
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # Reverse encryption
            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    image.save("decrypted_image.png")
    print("Decrypted image saved as decrypted_image.png")


def main():
    print("IMAGE ENCRYPTION TOOL")
    print("-" * 40)

    while True:
        print("\n1. Encrypt Image")
        print("2. Decrypt Image")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "3":
            print("Exiting program.")
            break

        key_input = input("Enter key (1-255): ")

        try:
            key = int(key_input)
            key = key % 256
        except ValueError:
            print("Invalid key! Using default key = 10")
            key = 10

        if choice == "1":
            encrypt_image("input_image.png", key)

        elif choice == "2":
            decrypt_image("encrypted_image.png", key)

        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()