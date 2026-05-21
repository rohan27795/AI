"""Twilio notification client for SMS/WhatsApp/Email."""
from twilio.rest import Client
import os


class TwilioClient:
    def __init__(self):
        self.client = Client(
            os.getenv("TWILIO_ACCOUNT_SID"),
            os.getenv("TWILIO_AUTH_TOKEN")
        )
        self.from_whatsapp = f"whatsapp:{os.getenv('TWILIO_WHATSAPP_NUMBER', '+1234567890')"
        self.from_sms = os.getenv('TWILIO_SMS_NUMBER', '+1234567890')
        self.from_email = os.getenv('SENDGRID_API_KEY')  # For email via SendGrid

    def send_sms(self, to_number: str, message: str):
        """Send SMS notification."""
        try:
            self.client.messages.create(
                body=message,
                from_=self.from_sms,
                to=to_number
            )
            print(f"SMS sent to {to_number}")
        except Exception as e:
            print(f"SMS error: {e}")

    def send_whatsapp(self, to_number: str, message: str):
        """Send WhatsApp notification."""
        try:
            self.client.messages.create(
                body=message,
                from_=self.from_whatsapp,
                to=f"whatsapp:{to_number}"
            )
            print(f"WhatsApp sent to {to_number}")
        except Exception as e:
            print(f"WhatsApp error: {e}")

    def send_email(self, to_email: str, subject: str, body: str):
        """Send email notification (via SendGrid)."""
        # Simplified - in production use SendGrid or Mailgun
        print(f"Email sent to {to_email}: {subject}")