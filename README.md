# Hysteria2 QR Code Generator

A tiny utility that turns a [Hysteria2](https://v2.hysteria.network/) connection
URI into a QR code image, so you can import the connection into your client
(NekoBox, Husi, Shadowrocket, …) by scanning it with your phone.

> ⚠️ **Security note**
> A Hysteria2 URI contains your server credentials — treat it like a password.
> It is stored only in the local `.env` file, and both `.env` and generated
> `*.png` images are git-ignored. If a URI ever leaks, rotate the password
> on the server.

## Requirements

- Python 3.8+

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/hysteria2-qr.git
cd hysteria2-qr

python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
```

## Usage

1. Put your URI into a local `.env` file (never committed):

   ```bash
   cp .env.example .env       # Linux / macOS
   copy .env.example .env     # Windows
   # then paste your real hy2:// URI into .env
   ```

2. Generate the QR code:

   ```bash
   python generate_qr.py
   ```

   Or pass the URI (and an optional output filename) directly:

   ```bash
   python generate_qr.py "hy2://user:pass@host:443?..." my-qr.png
   ```

The script prints the absolute path of the generated PNG
(`hysteria2-qr.png` by default).

## Files never committed

- `.env` — your real connection URI
- `*.png` — generated QR images (they encode the URI!)
