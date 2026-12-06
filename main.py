"""Entrypoint for Nightshift Tagline opt-v6 candidate H1 (W14 x R3-2 hybrid)."""

import os

TAGLINE = "Who paid whom? Nightshift totals x402 agent payments on-chain, then owns its errors publicly."


def run():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    run()
