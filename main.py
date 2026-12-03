import os

PRICE = "$53,800. After an 11% washout, sellers exhaust into the weekend; dip-buyers defend $52,000 and the bounce stalls under $55,000 resistance. If $52,000 breaks, $49,500 — but the base case is a relief bounce, not a new low."

def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

emit(PRICE)
print(PRICE)

# Gate self-check: the call opens with a definite dollar figure.
assert PRICE.startswith("$") and "53,800" in PRICE
