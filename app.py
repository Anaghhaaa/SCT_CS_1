from flask import Flask, request

app = Flask(__name__)

# Caesar Cipher Functions
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


@app.route("/", methods=["GET", "POST"])
def index():
    encrypted_text = ""
    decrypted_text = ""
    message = ""
    shift = 0

    if request.method == "POST":
        message = request.form.get("message", "")
        shift = int(request.form.get("shift", 0))
        encrypted_text = caesar_encrypt(message, shift)
        decrypted_text = caesar_decrypt(encrypted_text, shift)

    return f"""
    <html>
    <head>
        <title>🔐 Caesar Cipher Tool</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #1a1a2e, #16213e);
                color: #fff;
                text-align: center;
                padding: 50px;
            }}
            h1 {{
                font-size: 2.5em;
                margin-bottom: 20px;
            }}
            .container {{
                background: #0f3460;
                padding: 20px;
                border-radius: 15px;
                width: 50%;
                margin: auto;
                box-shadow: 0 0 15px #00f3ff;
            }}
            input, button {{
                padding: 10px;
                margin: 10px;
                border-radius: 8px;
                border: none;
                font-size: 1em;
            }}
            input {{
                width: 70%;
            }}
            button {{
                background: #00f3ff;
                color: #000;
                cursor: pointer;
                font-weight: bold;
            }}
            .result {{
                background: #1b1b3a;
                padding: 15px;
                border-radius: 10px;
                margin-top: 20px;
                text-align: left;
            }}
        </style>
    </head>
    <body>
        <h1>🔐 Caesar Cipher Encryption-Decryption 🚀</h1>
        <div class="container">
            <form method="POST">
                <input type="text" name="message" placeholder="Enter your message" value="{message}" required><br>
                <input type="number" name="shift" placeholder="Enter shift value" value="{shift}" required><br>
                <button type="submit">Encrypt & Decrypt</button>
            </form>
            <div class="result">
                <p><b>🔒 Encrypted Text:</b> {encrypted_text}</p>
                <p><b>🔓 Decrypted Text:</b> {decrypted_text}</p>
            </div>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
