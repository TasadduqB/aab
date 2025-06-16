from playwright.sync_api import expect
from ..test_data import people


def next_step(page):
    page.get_by_role("button", name="Continue").click()


def previous_step(page):
    page.get_by_role("button", name="Go back").click()


def load_job_change_form(page):
    page.goto("/docs/auslanderbehorde-job-change")


def start_job_change(page):
    page.get_by_role("button", name="Customize and print").click()


def fill_new_form_proceed(page):
    page.get_by_label(" I quit my job").check()
    page.get_by_label("Last day of work").fill('30/02/2026')
    page.get_by_label("Your full name").fill('Debbie Dev')
    page.get_by_label("Your address").fill('123 Wohnungstrasse')

def fill_new_form_stop(page):
    page.get_by_label(" I am changing jobs").check()
    page.get_by_label("Last day of work").fill('30/02/2026')
    page.get_by_label("Your full name").fill('Eddie Engineer')
    page.get_by_label("Your address").fill('123 Wohnungstrasseeeeeee')


"""

def fill_documents(page, multiple_people=False):
    for index in range(0, 5 if multiple_people else 1):
        doc = people[index]['id_document']
        page.get_by_label(doc['type'][0], exact=True).nth(index).set_checked(True)

        # Passport/ID card number. The name changes with the document type
        page.get_by_label('number').nth(index).fill(doc['number'])

        year, month, day = doc['issue_date']
        page.get_by_title("Day of the month").nth(index * 2).fill(day)
        page.get_by_title("Month", exact=True).nth(index * 2).fill(month)
        page.get_by_title("Year").nth(index * 2).fill(year)

        page.get_by_label('Issuing authority').nth(index).fill(doc['authority'])

        year, month, day = doc['expiration_date']
        page.get_by_title("Day of the month").nth(index * 2 + 1).fill(day)
        page.get_by_title("Month", exact=True).nth(index * 2 + 1).fill(month)
        page.get_by_title("Year").nth(index * 2 + 1).fill(year)


def fill_anmeldung_form_until(page, step=None, multiple_people=False):
    load_anmeldung_form(page)
    start_anmeldung(page)

    if step == 'newAddress':
        return

    fill_new_form(page)
    next_step(page)

    if step == 'oldAddress':
        return

    fill_old_address(page)
    next_step(page)

    if step == 'addPeople':
        return

    fill_people(page, multiple_people)
    next_step(page)

    if step == 'beiAddress':
        return

    fill_bei_address(page, multiple_people)
    next_step(page)

    if step == 'idDocuments':
        return

    fill_documents(page, multiple_people)
    page.get_by_role("button", name="Finish").click()
 """