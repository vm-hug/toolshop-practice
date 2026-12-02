"""B4.6. Contact form checks using ContactPage."""

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_contact_requires_a_subject(page):
    """Goal: check the Subject validation message.
    Precondition: no subject is selected on the contact form.
    Expected: submitting displays the required-subject message."""
    form = ContactPage(page).open()
    expect(form.subject).to_have_value("")
    form.submit()

    expect(form.subject_error).to_have_text("Subject is required")
