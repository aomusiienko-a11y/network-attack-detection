from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


class Server(BaseHTTPRequestHandler):

    def do_GET(self):
        logging.info(
            "Запит від %s: %s",
            self.client_address[0],
            self.path
        )

        response = {
            "status": "success",
            "message": "Цільовий сервер працює"
        }

        data = json.dumps(
            response, ensure_ascii=False
        ).encode("utf-8")

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    server = HTTPServer(("172.30.20.30", 8080), Server)

    logging.info("HTTP-сервер запущено на порту 8080")

    server.serve_forever()
