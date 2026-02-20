from flask import Flask, render_template, request, url_for
import qrcode
import os

app = Flask(__name__)

# ensure `static` exists for saving generated images
STATIC_DIR = os.path.join(app.root_path, "static")
os.makedirs(STATIC_DIR, exist_ok=True)


@app.route('/', methods=["GET", "POST"])
def home():
    qr_url = None
    try:
        if request.method == 'POST':
            text = request.form.get('text', '').strip()
            if text:
                img = qrcode.make(text)
                out_path = os.path.join(STATIC_DIR, 'qrcode.png')
                img.save(out_path)
                qr_url = url_for('static', filename='qrcode.png')

        return render_template('index.html', qr_url=qr_url)
    except Exception as exc:
        import traceback
        traceback.print_exc()
        return ("Internal error: " + str(exc)), 500


if __name__ == "__main__":
    app.run(debug=True)
