# Install ScopeGuard — PC and Android

## No install: public demo

Open https://kevnaighost.github.io/scopeguard/ in any browser.
Paste a scope and URLs, get the result instantly. No account,
nothing sent to a server.

Download ZIP: https://github.com/kevnaighost/kevnaighost.github.io/archive/refs/heads/main.zip

## One-line install

PC (Windows, macOS, Linux — Python 3.10+ and Git required):

```bash
pip install "git+https://github.com/kevnaighost/kevnaighost.github.io.git#subdirectory=scopeguard" && scopeguard web
```

Termux Android:

```bash
pkg install -y python git && pip install "git+https://github.com/kevnaighost/kevnaighost.github.io.git#subdirectory=scopeguard" && scopeguard web
```

Then open `http://127.0.0.1:8765/`.

## PC — Windows

1. Install Python from python.org (tick "Add Python to PATH").
2. Download or clone this repository, then open PowerShell in the folder:

```powershell
py -m scopeguard web
```

3. Open `http://127.0.0.1:8765/` in your browser. Done.
   CLI also works: `py -m scopeguard check examples\scope.json https://app.example.test --lang id`

## PC — macOS / Linux

```bash
python3 -m scopeguard web
# open http://127.0.0.1:8765/
python3 -m scopeguard check examples/scope.json https://app.example.test/login --lang id
```

Optional install as a command:

```bash
pip install .
scopeguard web
```

## Android — Termux (no APK needed)

1. Install Termux (F-Droid or Play Store).
2. In Termux:

```bash
pkg update && pkg install python git
git clone https://github.com/kevnaighost/kevnaighost.github.io.git
cd kevnaighost.github.io/scopeguard
python -m scopeguard web
```

3. Open Chrome on the same phone: `http://127.0.0.1:8765/`
   The page is responsive and touch-friendly. Keep Termux running while using it.

CLI on Android works too:

```bash
python -m scopeguard validate examples/scope.json
python -m scopeguard check examples/scope.json https://app.example.test/login --lang id
python -m scopeguard checklist --lang id
```

## About an APK

There is no official APK yet. The local web UI + Termux route above is the
supported Android path today; it is the same code as PC, fully offline after
cloning. An APK is on the roadmap and will only be announced when it is
actually built and tested.
