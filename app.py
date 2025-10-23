from flask import Flask, request, send_file
from flask_mail import Mail, Message
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# ========== CONFIGURE EMAIL ==========
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # Use Gmail SMTP
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'adarshsomankk94@gmail.com'  # ⚠️ Change this
app.config['MAIL_PASSWORD'] = 'zuulovbtecjujedr'      # ⚠️ Use app password, not Gmail password
app.config['MAIL_DEFAULT_SENDER'] = 'adarshsomankk94@gmail.com'

mail = Mail(app)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/submit', methods=['POST'])
def submit_report():
    comment = request.form.get('comment', '')
    file = request.files['photo']

    if file and file.filename:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        msg = Message("🛠️ Equipment Damage Report",
                      recipients=["sanixpertsadmin@sanixperts.ca"])
        msg.body = f"New damage report submitted:\n\nComment:\n{comment}"

        with open(filepath, 'rb') as f:
            msg.attach(filename, file.content_type, f.read())

        mail.send(msg)
        return 'Report submitted successfully!', 200

    return 'Submission failed. Please try again.', 500

if __name__ == '__main__':
    app.run(debug=True)
