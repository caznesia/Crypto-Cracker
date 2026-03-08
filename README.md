# Crypto Cracker

Generates random combinations of BIP39 mnemonic phrases with the help of the words in `english.txt`, derives Litecoin wallet addresses, and checks their balances through the BlockCypher API with optional proxy rotation.

---

## Known Issues / Limitations

**Finding a funded wallet is extremely unlikely.**
A valid 12-word BIP39 mnemonic has 2048^12 possible combinations. The odds of randomly generating a phrase that matches a wallet with funds are astronomically low. Do not run this expecting results.

**BlockCypher API rate limiting.**
The free tier of BlockCypher allows roughly 200 requests per hour per IP. Without proxies, the tool will start receiving errors or empty responses quickly. Use a rotating proxy list to reduce the impact. Even with proxies, heavy usage will hit limits.

**Slow by design.**
A 0.5 second delay between each check is built in to avoid instant rate limiting. Removing it will not improve results and will cause API failures faster.

---

## Requirements

- Python 3.8+
- pip packages:

```
pip install colorama mnemonic ecdsa base58 requests
```

---

## Files

| File | Purpose |
|---|---|
| `main.py` | Main script |
| `console.py` | Colored console logger |
| `english.txt` | BIP39 English wordlist |
| `proxies.txt` | Optional proxy list |
| `output/valid.txt` | Generated valid mnemonics |
| `output/balanced.txt` | Mnemonics with non-zero balance |

---

## Proxy Setup

Create a `proxies.txt` file in the same directory. Each line must follow this format:

```
username:password@host:port
```

If no proxies file is found, the tool runs on a direct connection.

---

## Usage

```
py main.py
```

You will be prompted to enter how many phrases to generate and check. Enter `0` for unlimited.

---

## How It Works

1. Loads the BIP39 wordlist from `english.txt`
2. Randomly samples 12 words to form a mnemonic phrase
3. Validates the checksum using the `mnemonic` library
4. Derives Litecoin addresses using derivation paths `m/84'/2'/0'/0` and `m/44'/2'/0'/0`
5. Queries the BlockCypher API for the balance of the first 5 derived addresses
6. Logs valid phrases to `output/valid.txt` and any with a balance to `output/balanced.txt`

---

## Output

Results are saved in the `output/` folder which is created automatically.

`balanced.txt` format:
```
<mnemonic phrase> | Balance: <amount> LTC | Address: <address>
```

---

## Notes

- The BlockCypher free tier has rate limits. Running too fast or without proxies may result in API errors.
- The `time.sleep(0.5)` between checks is intentional to avoid hitting rate limits.
- The window title updates with live stats on Windows.

---

## License

MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---

## Terms of Use

- Skidding, reselling, or redistributing this code as your own work is not allowed.
- Do not sell this tool or include it in paid packages without explicit permission from the original author.
- Credit must be given if this code is shared or modified publicly.

---

## Disclaimer

This tool is provided for educational and research purposes only. The author is not responsible for any actions taken using this software. By using this tool, you agree that you are solely responsible for your own conduct and any consequences that may follow. Use at your own risk.
