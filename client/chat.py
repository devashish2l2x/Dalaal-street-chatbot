import argparse
import os
import sys
import httpx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("message", nargs="?", default=None)
    parser.add_argument("--session", dest="session", default="default")
    parser.add_argument("--host", dest="host", default=os.getenv("HOST", "0.0.0.0"))
    parser.add_argument("--port", dest="port", default=os.getenv("PORT", "8000"))
    args = parser.parse_args()

    if not args.message:
        print("Usage: python -m client.chat --session default \"Hello\"")
        sys.exit(1)

    url = f"http://{args.host}:{args.port}/v1/chat"
    payload = {"session_id": args.session, "message": args.message}
    with httpx.Client(timeout=60) as client:
        r = client.post(url, json=payload)
        r.raise_for_status()
        data = r.json()
        print(data.get("reply", ""))


if __name__ == "__main__":
    main()

