from flask import Flask, render_template, request
import smtplib
from email.message import EmailMessage
from datetime import datetime

app = Flask(__name__)


EMAIL = 'sharwarirahandale@gmail.com'
PASSWORD = 'orhutnyakrwsqpkc'


def get_template(template_name, subject, body):

    templates = {

        "simple": f"""
        <html>
        <body>
            <h2>{subject}</h2>
            <p>{body}</p>
        </body>
        </html>
        """,

        "welcome": f"""
        <html>
        <body style="font-family:Arial;">
            <div style="padding:20px;background:#f4f4f4;">
                <h1>Welcome 🎉</h1>
                <p>{body}</p>
            </div>
        </body>
        </html>
        """,

        "event": f"""
        <html>
        <body>
            <div style="padding:20px;border:1px solid #ddd;">
                <h1>🎟 Event Registration Successful</h1>
                <p>{body}</p>
            </div>
        </body>
        </html>
        """,

        "certificate": f"""
        <html>
        <body>
            <div style="padding:30px;border:5px solid gold;text-align:center;">
                <h1>🏆 Certificate Notification</h1>
                <p>{body}</p>
            </div>
        </body>
        </html>
        """,

        "newsletter": f"""
        <html>
        <body>
            <div style="padding:20px;">
                <h1>📰 Newsletter</h1>
                <p>{body}</p>
            </div>
        </body>
        </html>
        """
    }

    return templates.get(template_name, templates["simple"])


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/send', methods=['POST'])
def send_mail():

    receivers = request.form['receivers'].split(',')
    subject = request.form['subject']
    body = request.form['message']
    template = request.form['template']

    file = request.files.get('attachment')

    attachment_name = (
    file.filename
    if file and file.filename
    else "No Attachment"
)

    try:

        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL, PASSWORD)

            for receiver in receivers:

                receiver = receiver.strip()

                msg = EmailMessage()

                msg['Subject'] = subject
                msg['From'] = EMAIL
                msg['To'] = receiver

                msg.set_content(body)

                html_content = get_template(
                    template,
                    subject,
                    body
                )

                msg.add_alternative(
                    html_content,
                    subtype='html'
                )

                if file and file.filename:

                    file.seek(0)

                    msg.add_attachment(
                        file.read(),
                        maintype='application',
                        subtype='octet-stream',
                        filename=file.filename
                    )

                smtp.send_message(msg)

 
            return render_template(
                    'success.html',
                     recipients_count=len(receivers),
                     template_label=template.title(),
                     attachment_name=attachment_name,
                     timestamp=datetime.now().strftime("%d %b %Y, %I:%M %p")
        )
      

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)