"""HTTP client for sending notifications to the notification service."""
import os
import httpx

BASE_URL = os.getenv("NOTIFICATION_SERVICE_URL", "http://notification-service:8000")

class NotificationClient:
    def __init__(self, base_url: str | None = None):
        self.base_url = base_url or BASE_URL
        self.client = httpx.AsyncClient()

    async def send_notification(self, payload: dict) -> dict:
        """Send a POST request to the notification service.
        Args:
            payload: dict matching NotificationRequest schema.
        Returns:
            JSON response dict.
        """
        url = f"{self.base_url}/notify/send"
        response = await self.client.post(url, json=payload)
        response.raise_for_status()
        return response.json()
