from flask import Flask, render_template, request, send_file
import qrcode
import io

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("style.html")


@app.route("/generate", methods=["POST"])
def generate():

    choice = request.form.get("choice")

    # 1. Hidden Message
    if choice == "1":
        text = request.form.get("message", "")

    # 2. Contact Information
    elif choice == "2":
        name = request.form.get("name", "")
        phone = request.form.get("phone", "")
        email = request.form.get("email", "")

        text = (
            "BEGIN:VCARD\n"
            "VERSION:3.0\n"
            f"FN:{name}\n"
            f"TEL:{phone}\n"
            f"EMAIL:{email}\n"
            "END:VCARD"
        )

    # 3. URL
    elif choice == "3":
        text = request.form.get("url", "")

    # 4. WiFi Password
    elif choice == "4":
        ssid = request.form.get("ssid", "")
        password = request.form.get("password", "")

        text = f"WIFI:T:WPA;S:{ssid};P:{password};;"

    # 5. Location
    elif choice == "5":
        latitude = request.form.get("latitude", "")
        longitude = request.form.get("longitude", "")

        text = f"geo:{latitude},{longitude}"

    # 6. File
    elif choice == "6":
        text = request.form.get("file_path", "")

    else:
        return "Invalid choice", 400

    if not text.strip():
        return "Please enter valid information", 400

    # Generate QR Code
    img = qrcode.make(text)

    # Store image in memory
    img_io = io.BytesIO()
    img.save(img_io, format="PNG")
    img_io.seek(0)

    return send_file(img_io, mimetype="image/png")

from flask import send_from_directory

@app.route("/service-worker.js")
def service_worker():
    return send_from_directory(
        "static",
        "service-worker.js",
        mimetype="application/javascript"
    )


if __name__ == "__main__":
    app.run(debug=True)