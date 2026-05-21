"""Integration modules for ATS screening and notification."""
from screening import perform_screening
from notification_service.client import NotificationClient
import uuid

class ScreeningNotificationService:
    def __init__(self):
        self.notification_client = NotificationClient()

    def handle_pass(self, candidate_data: dict):
        """Send notifications when ATS screening passes."""
        candidate_id = candidate_data.get('candidate_id', str(uuid.uuid4()))
        message = f"Interview Invitation: You've passed ATS screening with {candidate_data['similarity_score']:.2f}% match"

        # Send via multiple channels if available
        self.notification_client.send_sms(candidate_data['phone'], message)
        if candidate_data.get('email'):
            self.notification_client.send_email(candidate_data['email'], message)

    def handle_fail(self, candidate_data: dict):
        """Send rejection notifications."""
        message = f"ATS Screening Failed: Your resume matched at {candidate_data['similarity_score']:.2f}%"""
        self.notification_client.send_email(candidate_data['email'], message) if candidate_data.get('email') else None