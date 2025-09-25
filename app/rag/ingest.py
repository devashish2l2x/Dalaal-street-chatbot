import argparse
import glob
import os
from typing import List

from .embed import embed_texts
from .store import build_index, save_index


def load_files(paths: List[str]) -> List[str]:
    texts: List[str] = []
    for p in paths:
        for file in glob.glob(p, recursive=True):
            if not os.path.isfile(file):
                continue
            try:
                with open(file, "r", encoding="utf-8", errors="ignore") as f:
                    texts.append(f.read())
            except Exception:
                pass
    return texts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", help="File globs to ingest, e.g. docs/**/*.md")
    args = parser.parse_args()

    docs = load_files(args.paths)
    if not docs:
        print("No documents found")
        return

    embeddings = embed_texts(docs)
    index = build_index(embeddings, docs)
    save_index(index, docs)
    print(f"Ingested {len(docs)} documents.")


if __name__ == "__main__":
    main()

