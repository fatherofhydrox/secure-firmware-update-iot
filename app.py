from flask import Flask, send_file, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Secure Firmware Update Server Running"

@app.route("/metadata")
def metadata():
    return send_file("metadata.json")

@app.route("/firmware")
def firmware():
    return send_file("firmware_v2.bin", as_attachment=True)

@app.route("/signature")
def signature():
    return send_file("firmware_v2.sig", as_attachment=True)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)