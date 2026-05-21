# Notification System

## Twilio Integration

- SMS: Short interview invites and reminders
- WhatsApp: Detailed interview information
- Email: Complete interview details and status updates

## Flow

1. Candidate passes ATS screening (score >= 80%)
2. ai-service sends event to Kafka
3. notification-service consumes event
4. Sends notification via Twilio API
5. Logs notification status

## Implementation

```python
from twilio.rest import Client

twilio_client = Client(account_sid, auth_token)

def send_notification(to, body, channel):
    if channel == "sms":
        twilio_client.messages.create(body=body, from_="+1234567890", to=to)
    elif channel == "whatsapp":
        twilio_client.messages.create(body=body, from_="whatsapp:+1234567890", to=to)
    elif channel == "email":
        # Send email via Twilio SendGrid or similar
        pass
```

## Use Cases

- Interview invite
- Interview reminder (24h before)
- Status updates (passed, failed, scheduled)