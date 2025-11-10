# 🏏 IPL NRR Calculator

**🎯 Overview**
A powerful Net Run Rate (NRR) and match result calculator for T20 (IPL-style) matches. This project provides both a web interface and CLI tool to compute match outcomes and NRR for various scenarios including full matches, all-outs, rain-affected games, early chases, and tied/abandoned matches.

## ✨ Features

- 🎮 Calculate match result (Team 1 wins / Team 2 wins / Tied / No Result)
- 📊 Compute Net Run Rate (NRR) with support for:
  - 🎯 Full 20-over matches
  - ⚡ Early chase finishes
  - 🌧️ Rain-affected matches
  - 🎳 All-out scenarios
- 🔄 Two usage modes:
  - 🌐 **Web UI**: Modern responsive interface with Flask
  - 💻 **CLI**: Quick terminal calculations

## 📁 Project Structure

```
ipl-calculator/
├─ app.py                # 🌐 Flask backend
├─ calculator.py         # 💻 CLI calculator
├─ templates/
│  └─ index.html        # 📱 Frontend template
├─ static/
│  └─ style.css         # 🎨 Frontend styles
├─ README.md            # 📚 Documentation
└─ LICENSE              # ⚖️ License file
```

## 🛠️ Tech Stack

- 🐍 Python 3.8+
- 🌶️ Flask framework
- 🎨 HTML5/CSS3/JavaScript

---

## 🚀 Installation

1. 📥 Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/ipl-nrr-calculator.git
   cd ipl-nrr-calculator
   ```

2. 🔧 Create and activate virtual environment:
   ```bash
   python -m venv venv
   # macOS / Linux
   source venv/bin/activate
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```

3. 📦 Install dependencies:
   ```bash
   pip install Flask flask-cors
   ```

## 🎮 Running the Application

### 🌐 Web Interface

1. 🚀 Start the server:
   ```bash
   python app.py
   ```

2. 🌍 Open in browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

3. 📝 Enter match details and click **Calculate NRR**

> 💡 **Tip**: If using a different host/port, update the API URL in `index.html`

## 🔌 API Reference

### 📡 Calculate Endpoint

- 🎯 **URL**: `/calculate`
- 📝 **Method**: `POST`
- 🔤 **Content-Type**: `application/json`

### 📊 Request Parameters

| Field | Type | Description |
|-------|------|-------------|
| `score1` | 🔢 Integer | Team 1's total score |
| `wickets1` | 🎳 Integer | Team 1's wickets lost |
| `allotted1` | ⏱️ Integer | Overs allotted to Team 1 |
| `played1` | 🕒 String | Overs played (e.g., "20" or "19.5") |
| `score2` | 🔢 Integer | Team 2's total score |
| `wickets2` | 🎳 Integer | Team 2's wickets lost |
| `allotted2` | ⏱️ Integer | Overs allotted to Team 2 |
| `played2` | 🕒 String | Overs played (e.g., "18.3") |

**Example request**:

```json
{
  "score1": "160",
  "wickets1": "5",
  "allotted1": "20",
  "played1": "20",
  "score2": "161",
  "wickets2": "6",
  "allotted2": "20",
  "played2": "19.2"
}
```

**Example response** (JSON):

```json
{
  "result": "TEAM 2 WINS<br>Winning Team Runrate: +8.03<br>Losing Team Runrate: -8.03"
}
```

> The backend returns HTML-formatted strings for display in the frontend's `#output` container.

---

## CLI usage

Run the standalone script to use the command-line version:

```bash
python "IPL NRR CALCULATOR.py"
```

The script will prompt for the same inputs as the web UI and print the result and NRR to the console.

---

## How overs are handled

- Overs are accepted in a `overs.balls` notation (e.g. `19.5` means 19 overs + 5 balls). The code converts this to a decimal over count by converting the balls portion into sixths. For example, `19.5` becomes `19 + 5/6 = 19.8333...`.
- Several match conditions are addressed (full 20 overs, team all-out, chasing side finishing early, reduced overs due to rain where both/allotted overs are equal or unequal).

---

## Known limitations & suggestions

- Input validation is minimal. Non-numeric or out-of-range fields may raise exceptions.
- The frontend currently calls `http://127.0.0.1:5000/calculate` directly — update if you deploy to a different host or enable relative paths when serving both frontend and backend together.
- Does not support Duckworth–Lewis–Stern (DLS) adjustments. If you want DLS compatibility for interrupted matches, integrate a DLS library or algorithm.

---

## Contribution

Contributions, bug reports, and feature requests are welcome. If you want to improve the repo:

1. Fork the repository
2. Create a branch (`feature/your-feature`)
3. Commit your changes and open a PR

Please include tests for any logic changes (especially around overs conversion and edge cases such as all-out innings).

---

## License

This repository is licensed under the MIT License — see the `LICENSE` file for details.

---

## Author

Sanjay Virat