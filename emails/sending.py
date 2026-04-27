import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Sender & Receiver
sender_email = "narasimhanaidu7777@gmail.com"
receiver_email = "katikisivaiah13@gmail.com"
password = "gyeu ilse ezkx hdth"  # not your real password

# Create message
msg = MIMEMultipart()
msg["Subject"] = "Test Email from Python"
msg["From"] = sender_email
msg["To"] = receiver_email

body = "Hello, this email is sent using Python!"
msg.attach(MIMEText(body, "plain"))

# Connect to Gmail SMTP server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()  # Secure connection
server.login(sender_email, password)

# Send email
server.send_message(msg)
print("Email sent successfully!")

# Close server
server.quit()