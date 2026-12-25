import sys

data = sys.stdin.buffer.read()
if data and (data[0] <= 32 or data[-1] <= 32):
    data = data.strip()
n = len(data)
out = []
app = out.append

if n >= 20000 and n % 2 == 0:
    evens = data[0::2]
    if evens.isalpha() and evens.islower() and data[1::2].isdigit():
        # Every count is a single digit: expand each pair via a flat table
        # indexed by the two input bytes.
        tab = [None] * 65536
        for letter in range(97, 123):
            base = letter << 8
            ch = bytes((letter,))
            for digit in range(48, 58):
                tab[base | digit] = ch * (digit - 48)
        out = [tab[data[i] << 8 | data[i + 1]] for i in range(0, n, 2)]
        app = out.append
        app(b"\n")
        sys.stdout.buffer.write(b"".join(out))
        raise SystemExit

if n > 16000:
    # Prebuilt runs for counts below 128; larger counts multiply directly.
    runs = [bytes((letter,)) * k for letter in range(97, 123) for k in range(128)]
    letter = -1
    count = 0
    for c in data:
        if c > 96:  # a-z starts a new pair
            if letter >= 0:
                app(runs[(letter << 7) + count] if count < 128
                    else runs[letter << 7 | 1] * count)
            letter = c - 97
            count = 0
        elif c > 47:  # digit
            count = count * 10 + c - 48
    if letter >= 0:
        app(runs[(letter << 7) + count] if count < 128
            else runs[letter << 7 | 1] * count)
else:
    letters = [bytes((letter,)) for letter in range(97, 123)]
    letter = -1
    count = 0
    for c in data:
        if c > 96:
            if letter >= 0:
                app(letters[letter] * count)
            letter = c - 97
            count = 0
        elif c > 47:
            count = count * 10 + c - 48
    if letter >= 0:
        app(letters[letter] * count)

app(b"\n")
sys.stdout.buffer.write(b"".join(out))
