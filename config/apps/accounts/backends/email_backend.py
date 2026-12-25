import requests
from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend


class RelayEmailBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        sent = 0
        for message in email_messages:
            text, html = message.body, None
            if message.content_subtype == 'html':
                text, html = '', message.body
            for content, mimetype in getattr(message, 'alternatives', []):
                if mimetype == 'text/html':
                    html = content
            try:
                response = requests.post(
                    settings.MAIL_RELAY_URL,
                    json={
                        'secret': settings.MAIL_RELAY_SECRET,
                        'to': message.recipients(),
                        'subject': str(message.subject),
                        'text': text,
                        'html': html,
                    },
                    timeout=30,
                )
                response.raise_for_status()
                result = response.json()
                if not result.get('ok'):
                    raise RuntimeError(f'mail relay: {result.get('error')}')
                sent += 1
            except Exception:
                if not self.fail_silently:
                    raise
        return sent
