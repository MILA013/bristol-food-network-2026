import json
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer


class PaymentAPI(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {
                "status": "healthy",
                "service": "Payment API"
            })
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/payments":
            self.send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers["Content-Length"])
            data = json.loads(self.rfile.read(length))

            amount = float(data.get("amount", 0))
            method = data.get("paymentMethod")
            result = data.get("paymentResult")

            if (
                not 0 < amount < float("inf")
                or method not in [
                    "debit_card", "credit_card", "paypal"
                ]
                or result not in ["success", "failed"]
            ):
                self.send_json(400, {
                    "error": "Invalid payment details"
                })
                return

            successful = result == "success"

            response = {
                "paymentSuccessful": successful,
                "paymentStatus": (
                    "Successful" if successful else "Failed"
                ),
                "transactionId": str(uuid.uuid4()),
                "amount": amount,
                "currency": "GBP",
                "provider": "Simulated Payment API"
            }

            print("Payment processed:", response, flush=True)
            self.send_json(200, response)

        except (ValueError, TypeError, KeyError):
            self.send_json(400, {
                "error": "Invalid payment request"
            })


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 5001), PaymentAPI)

    print("Payment API running on http://127.0.0.1:5001")
    print("Waiting for payment requests...")

    server.serve_forever()