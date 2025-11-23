from flask import Flask
from router.balance_router import balance_bp

app = Flask(__name__)
app.register_blueprint(balance_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
