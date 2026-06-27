


class Email:
    def send(self):
        print("Email sent successfully")


class SMS:
    def send(self):
        print("SMS sent successfully")


class WhatsApp:
    def send(self):
        print("WhatsApp message sent successfully")


notifications = [Email(), SMS(), WhatsApp()]

for notification in notifications:
    notification.send()
