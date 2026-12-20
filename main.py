import os


def solve(data):
    # Parity is decided by the last digit alone, so odd integers (however
    # large) never need parsing; even ones go through int() for exact
    # big-integer squares. A digit's ASCII code has the same parity as
    # the digit itself ('0' is 48).
    total = 0
    parse = int
    for tok in data.split():
        if tok[-1] & 1 == 0:
            x = parse(tok)
            total += x * x
    return total


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = f.read()
    os.makedirs(outp, exist_ok=True)
    with open(os.path.join(outp, name.rsplit(".", 1)[0] + ".out"), "wb") as f:
        f.write(str(solve(data)).encode() + b"\n")


main()
