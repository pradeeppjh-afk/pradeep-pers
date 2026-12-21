import argparse

from pradeep_pers.app import create_app


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the academic center website.")
    parser.add_argument("--host", default="127.0.0.1", help="address to bind")
    parser.add_argument("--port", type=int, default=8000, help="port to bind")
    args = parser.parse_args()
    create_app().run(host=args.host, port=args.port, debug=False)
