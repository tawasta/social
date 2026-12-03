import re

from markupsafe import Markup

from odoo import models

from odoo.addons.mail.models.mail_mail import _UNFOLLOW_REGEX


class AccountMove(models.Model):
    _inherit = "account.move"

    def _notify_by_email_render_layout(
        self, message, recipients_group, msg_vals=False, render_values=None
    ):
        body = super()._notify_by_email_render_layout(
            message, recipients_group, msg_vals=msg_vals, render_values=render_values
        )
        if not body:
            return body
        # Stripped from the rendered layout so that it works with every layout,
        # and mail.mail then skips the follower lookup for the unfollow link.
        stripped = re.sub(_UNFOLLOW_REGEX, "", body)
        # Only a span is removed from already rendered HTML, so it stays safe.
        return Markup(stripped) if isinstance(body, Markup) else stripped
