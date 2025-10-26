from flask import Flask, render_template
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
app = Flask(__name__)
EMAIL_SENDER = "murungaiml@gmail.com"
EMAIL_RECEIVER = "praneshvijay326@gmail.com"
EMAIL_PASSWORD = "ehwu kzby yabm bkjp"
SMTP_SERVER = "smtp.gmail.com"  # Change if using Outlook/Yahoo
SMTP_PORT = 587  # Use 465 for SSL

def send_email(subject, message):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg['Subject'] = subject

    # HTML Email Body
    html_content = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
        <div style="max-width: 600px; background: white; padding: 20px; border-radius: 10px; 
                    box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1); text-align: center;">
            <h2 style="color: #ff4500;">🌿 Weather Alert: Immediate Attention Needed! 🔥</h2>
            <p style="font-size: 16px; color: #333;">
                {message}
            </p>
            <hr style="border: none; border-top: 1px solid #ddd;">
            <p style="font-size: 14px; color: #777;">
                Stay updated with the latest weather conditions to ensure healthy plant growth! 🌱
            </p>
            <a href="http://yourwebsite.com/weather-dashboard" style="background-color: #ff4500; 
               color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">
                Check Weather Dashboard
            </a>
        </div>
    </body>
    </html>
    """

    msg.attach(MIMEText(html_content, 'html'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print("Error sending email:", str(e))

@app.route('/send-alert')
def send_alert():
    send_email("🚨 Weather Alert!", "Temperature is too high! Water the plants immediately. 🌿💧")
    return "Alert email sent!"

@app.route('/')
def home():
    return render_template('main.html')

@app.route('/we')
def we():
    return render_template('we.html')

@app.route('/gui')
def gui():
    return render_template('gui.html')
@app.route('/index')
def index():
    return render_template('index.html')
@app.route('/monitoring')
def monitoring():
    return render_template('monitoring.html')
@app.route('/culti')
def culti():
    return render_template('cultivation guide.html')
@app.route('/recommend')
def recommend():
    return render_template('recommend.html')


if __name__ == '__main__':
    app.run(debug=True)

