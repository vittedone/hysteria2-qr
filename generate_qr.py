import os
import sys

import qrcode


def load_dotenv() -> bool:
    """Load environment variables from a local .env file when python-dotenv is installed."""
    try:
        dotenv = __import__("dotenv")
        if hasattr(dotenv, "load_dotenv"):
            return bool(dotenv.load_dotenv())
    except ImportError:
        return False
    return False


load_dotenv()

DEFAULT_OUTPUT = "hysteria2-qr.png"


def main() -> None:
    # URI берётся из аргумента командной строки или из .env (HYSTERIA2_URI)
    uri = sys.argv[1] if len(sys.argv) > 1 else os.getenv("HYSTERIA2_URI")
    if not uri:
        print("Error: no Hysteria2 URI found.")
        print("Pass it as an argument or set HYSTERIA2_URI in a local .env file (see .env.example).")
        sys.exit(1)

    output = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUTPUT

    qr = qrcode.make(uri)
    with open(output, "wb") as f:
        qr.save(f)

    print(f"QR code saved to: {os.path.abspath(output)}")


if __name__ == "__main__":
    main()