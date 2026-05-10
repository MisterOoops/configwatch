import http.server
import shutil
import socketserver
import ssl
from urllib.parse import parse_qs, urlparse

from components.config_diff import make_snapshot_path
from components.logger import logger
from components.rollback import rollback


class MyHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"Request received: {self.path}")
        self.send_response(200)

        self.send_header("Content-type", "text/html")
        self.end_headers()

        if "/approve" in self.path:
            parsed_url = urlparse(self.path)
            filepath = parse_qs(parsed_url.query)["filepath"][0]
            snapshot_path = make_snapshot_path(filepath, self.config["snapshot_dir"])
            shutil.copy(filepath, snapshot_path)
            logger.info("Ok, config will not change")
        elif "/rollback" in self.path:
            parsed_url = urlparse(self.path)
            filepath = parse_qs(parsed_url.query)["filepath"][0]
            print(f"Rolling back: {filepath}")
            rollback(filepath, self.config)


def start_web_server(config):
    web_server_addr = config["http_server"]["ip_addr"]
    web_server_port = config["http_server"]["port"]

    Handler = MyHandler

    MyHandler.config = config

    with socketserver.TCPServer((web_server_addr, web_server_port), Handler) as httpd:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(
            config["http_server"]["ssl_cert"], config["http_server"]["ssl_key"]
        )
        httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
        logger.info(f"Web server started at {web_server_port} port")
        httpd.serve_forever()
