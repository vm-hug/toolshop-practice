"""B4.6. Contact form checks using ContactPage."""

from playwright.sync_api import expect

from pages.contact_page import ContactPage


def test_contact_requires_a_subject(page):
    """Goal: check the Subject validation message.
    Precondition: no subject is selected on the contact form.
    Expected: submitting displays the required-subject message."""
    form = ContactPage(page).open().submit()
    expect(form.errors).to_contain_text(["Subject is required"])
