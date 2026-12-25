import json
from urllib.request import Request, urlopen

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend


class RelayEmailBackend(BaseEmailBackend):
    """Sends mail through the Cloudflare Worker relay (no attachments)."""

    def send_messages(self, email_messages):
        sent = 0
        for message in email_messages:
            try:
                self._send(message)
                sent += 1
            except Exception:
                if not self.fail_silently:
                    raise
        return sent

    def _send(self, message):
        if message.attachments:
            raise ValueError("RelayEmailBackend does not support attachments")

        is_html = message.content_subtype == "html"
        text = None if is_html else message.body
        html = message.body if is_html else None
        for content, mimetype in getattr(message, "alternatives", []):
            if mimetype == "text/html":
                html = content

        payload = {
            "to": message.to,
            "cc": message.cc,
            "bcc": message.bcc,
            "reply": message.reply_to[0] if message.reply_to else None,
            "subject": str(message.subject),
            "text": text,
            "html": html,
        }
        request = Request(
            settings.MAIL_RELAY_URL,
            data=json.dumps(payload).encode(),
            headers={
                "Authorization": f"Bearer {settings.MAIL_RELAY_SECRET}",
                "Content-Type": "application/json",
                "User-Agent": "django-mail-relay",
            },
            method="POST",
        )
        # urlopen raises HTTPError for 4xx/5xx responses
        with urlopen(request, timeout=20):
            pass
