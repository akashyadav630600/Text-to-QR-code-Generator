# Text-to-QR-code-Generator

A simple Flask web application that converts text input into QR codes.

## Features

- Input any text
- Generate a QR code image
- Display the generated QR code on the web interface
- Built with Flask and Python

## Prerequisites

- Python 3.14+
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/akashyadav630600/Text-to-QR-code-Generator.git
cd Text-to-QR-code-Generator
```

2. Create a virtual environment:
```bash
python -m venv .env
```

3. Activate the virtual environment:
   - **Windows (PowerShell):**
   ```powershell
   .\.env\Scripts\Activate.ps1
   ```
   - **Windows (Command Prompt):**
   ```cmd
   .env\Scripts\activate.bat
   ```
   - **macOS/Linux:**
   ```bash
   source .env/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://127.0.0.1:5000/
```

3. Enter text in the form and click **Submit** to generate a QR code.

4. The generated QR code will be displayed on the page.

## Project Structure

```
.
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # HTML template
├── static/
│   └── qrcode.png        # Generated QR code images
└── .env/                 # Virtual environment (not committed)
```

## Dependencies

- **Flask** - Web framework
- **qrcode** - QR code generation
- **Pillow** - Image processing

See `requirements.txt` for exact versions.

## License

This project is open source and available under the MIT License.

## Author

Akash Yadav
