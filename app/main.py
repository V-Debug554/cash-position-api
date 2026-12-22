from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


accounts = [
    {"name": "Nairobi", "currency": "USD", "balance": 50000},
    {"name": "Kigali", "currency": "USD", "balance": 30000},
    {"name": "Kampala", "currency": "USD", "balance": 20000}
]


@app.get("/positions")
def positions():
    total = sum(account["balance"] for account in accounts)

    return jsonify(
        accounts=accounts,
        currency="USD",
        total_balance=total
    )
