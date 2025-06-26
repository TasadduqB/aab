from playwright.sync_api import expect
from . import fill_new_form_termination, get_city, get_country_english, get_dates, next_step,  select_english, start_job_change, get_country_german, load_job_change_form, fill_new_form_resignation,  fill_personal_details
from ..test_data import people

[today_input, today_output_de, today_output_en] = get_dates()

# done: test that form dynamic responses work as expected and show the right outputs
# done: test that all inputs are coming through English template
# done: test that all inputs are coming through in German template
# todo: test ausb switches
# ? Ask Nick about multiline address, all caps

def test_termination(page):

    load_job_change_form(page)
    start_job_change(page)
    fill_new_form_termination(page, today_input)
    next_step(page)
    expect(page.get_by_text("Betreff: Mitteilung über Arbeitsplatzkündigung")).to_be_visible()
    expect(page.get_by_text(f"Mein letzter Arbeitstag war am {today_output_de}.")).to_be_visible()
    expect(page.get_by_text(f"dass mein Arbeitgeber mein Arbeitsverhältnis beendet hat")).to_be_visible()

    select_english(page)
    expect(page.get_by_text("Subject: Notification of job termination")).to_be_visible()
    expect(page.get_by_text(f"My last day of work was on {today_output_de}.")).to_be_visible()
    expect(page.get_by_text(f"that my employer has terminated my employment.")).to_be_visible()

def test_resignation(page):
    load_job_change_form(page)
    page.get_by_role("button", name="Customize and print").click()
    fill_new_form_resignation(page, today_input)
    next_step(page)
    expect(page.get_by_text("dass ich meinen Job gekündigt habe.")).to_be_visible()
    expect(page.get_by_text(f"Mein letzter Arbeitstag war am {today_output_de}.")).to_be_visible()

    select_english(page)
    expect(page.get_by_text(" that I have quit my job")).to_be_visible()
    expect(page.get_by_text(f"My last day of work was on {today_output_de}.")).to_be_visible()

def test_personal_details(page):
    for person in people:
        load_job_change_form(page)
        start_job_change(page)
        fill_personal_details(page, person)
        next_step(page)
        city = get_city(person)
        country = get_country_german(page, person)

        expect(page.get_by_text(f"Name: {person["first_name"]} {person["last_name"]} Datum: {today_output_de}")).to_be_visible()
        expect(page.get_by_text(f"{person["first_name"]} {person["last_name"]}, {person['local_address']['street']}")).to_be_visible()
        expect(page.get_by_text(f"Mit freundlichen Grüßen, {person["first_name"]}")).to_be_visible()
        expect(page.get_by_text(f"Ich wurde am {person["birth_date"]} in {city} geboren."))
        expect(page.get_by_text(f" Ich bin Staatsangehöriger von {country}")).to_be_visible()

        country = get_country_english(page, person)
        select_english(page)

        expect(page.get_by_text(f"Name: {person["first_name"]} {person["last_name"]} Date: {today_output_en}")).to_be_visible()
        expect(page.get_by_text(f"{person["first_name"]} {person["last_name"]}, {person['local_address']['street']}")).to_be_visible()
        expect(page.get_by_text(f"Best regards, {person["first_name"]}")).to_be_visible()
        expect(page.get_by_text(f"I was born on {person["birth_date"]} in {city}."))
        expect(page.get_by_text(f" I am a citizen of {country}")).to_be_visible()



















