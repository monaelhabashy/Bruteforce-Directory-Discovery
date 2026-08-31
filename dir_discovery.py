import sys
import requests

WORDLIST_FILE = "wordlist.txt"
RESULTS_FILE = "results.txt"
INTERESTING_CODES = (200, 403)
TIMEOUT = 5


def load_wordlist(path):
    try:
        with open(path, "r") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print(f"[!] File '{path}' not found.")
        sys.exit(1)

    # remove empty lines and comments
    return [line for line in lines if line and not line.startswith("#")]


def main():
    base_url = input("Base URL: ").strip().rstrip("/")
    if not base_url.startswith(("http://", "https://")):
        print("[!] URL must start with http:// or https://")
        sys.exit(1)

    paths = load_wordlist(WORDLIST_FILE)
    print(f"[*] Loaded {len(paths)} paths.")
    print(f"[*] Target: {base_url}\n")

    found_results = []
    session = requests.Session()

    for path in paths:
        url = f"{base_url}/{path.lstrip('/')}"
        try:
            res = session.get(url, timeout=TIMEOUT, allow_redirects=False)
            if res.status_code in INTERESTING_CODES:
                print(f"[{res.status_code}] {url}")
                found_results.append(f"[{res.status_code}] {url}")
        except Exception as e:
            print(f"[!] Error on {url}: {e}")

    # save results
    with open(RESULTS_FILE, "w") as f:
        if found_results:
            f.write("\n".join(found_results) + "\n")
        else:
            f.write("No results found.\n")

    print(f"\n[*] Done. Saved {len(found_results)} result(s).")


if __name__ == "__main__":
    main()
