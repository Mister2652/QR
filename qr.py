import qrcode 
while True:
    print("----QR Code Generator----")
    print("1. Hidden message")
    print("2. Contact information")
    print("3. URL")
    print("4.Wifi password")
    print("5.location")
    print("6.file")
    print("7. Exit")
    choice = input("Enter your choice (1-7): ")
    if choice == '1':
        text = input("Enter the hidden message: ")
        img = qrcode.make(text)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")
        img.save(filename + ".png")
        print("QR code for hidden message generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")


    elif choice == '2':
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email address: ")
        contact_info = ["BEGIN:VCARD", "VERSION:3.0"]
        contact_info.append(f"\nFullname:{name}")
        contact_info.append(f"\nTEL:{phone}")
        contact_info.append(f"\nEMAIL:{email}")
        contact_info.append("\nEND:VCARD")
        vcard="\n".join(contact_info)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")

        img = qrcode.make(vcard)
        img.save( filename + ".png")
        print("QR code for contact information generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")

    elif choice == '3':
        url =input("Enter the URL: ")
        img = qrcode.make(url)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")
        img.save( filename + ".png")
        print("QR code for URL generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")

    elif choice == '4':
        ssid = input("Enter the WiFi SSID: ")
        password = input("Enter the WiFi password: ")
        wifi_info = f"WIFI:T:WPA;S:{ssid};P:{password};;"
        img = qrcode.make(wifi_info)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")
        img.save(filename + ".png")
        print("QR code for WiFi password generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")


    elif choice == '5':
        latitude = input("Enter the latitude: ")
        longitude = input("Enter the longitude: ")
        location_info = f"geo:{latitude},{longitude}"
        img = qrcode.make(location_info)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")
        img.save( filename + ".png")
        print("QR code for location generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")

    elif choice == '6':
        file_path = input("Enter the file path: ")
        img = qrcode.make(file_path)
        print("save the QR code as:")
        filename = input("Enter the filename (with .png extension): ")
        img.save( filename + ".png")
        print("QR code for file generated and saved as '" + filename + ".png'.")
        img.show(filename + ".png")

    elif choice == '7':
        print("Exiting the QR Code Generator.")
        break
