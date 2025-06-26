from datetime import datetime
from playwright.sync_api import expect


def next_step(page):
    page.get_by_role("button", name=" Preview and print ").click()


def previous_step(page):
    page.get_by_role("button", name=" Customize ").click()


def load_job_change_form(page):
    page.goto("/docs/auslanderbehorde-job-change")

def start_job_change(page):
    page.get_by_role("button", name="Customize and print").click()

def get_city(person) -> str:
        place = person["birth_place"]
        places = place.split(',')
        city = places[0].strip()
        return city
# todo replace these once you add data values
def get_country_german(page, person) -> str:
    page.add_script_tag(path="../templates/_js/countriesInGerman.js")
    country = page.evaluate("""(person)=>{
                                return countriesInGerman.all[person.nationality_code]
                                }""",
                                person)
    return country


def get_country_english(page, person) -> str:
    page.add_script_tag(path="../templates/_js/countries.js")
    country = page.evaluate("""(person)=>{
                                return countriesInGerman.all[person.nationality_code]
                                }""",
                                person)
    return country



def select_english(page) -> None:
    page.get_by_role("button", name=" English ").click()


def fill_new_form_resignation(page, date_string):
    page.get_by_label(" I quit my job").check()
    page.get_by_label("Last day of work").type(date_string)

def fill_new_form_termination(page, date_string):
    page.get_by_label(" I was fired or laid off ").check()
    page.get_by_label("Last day of work").type(date_string)


def fill_new_form_job_change(page, date_string):
    page.get_by_label(" I am changing jobs").check()
    page.get_by_label("Last day of work").type(date_string)

        #page.locator("auslaenderbehoerde").select_option("other")

def fill_personal_details(page, person) -> None:
    address = person["local_address"]
    page.get_by_label("Your full name").fill(f"{person["first_name"]} {person["last_name"]}")
    test_zusatz = address.get('zusatz')
    if test_zusatz:
        street = address['street'] + test_zusatz
    else:
        street = address['street']
    page.get_by_label("Your address").fill(f"{street} \n {address['post_code']} {address['city']}")
    year, month, day = person['birth_date']
    bday_str = day + month + year
    page.get_by_label("Date of birth").type(bday_str)
    city = get_city(person)
    page.get_by_label("Place of birth").type(city)
    page.get_by_label("Nationality").click()
    page.get_by_label("Nationality").type(person["nationality"])

def non_berlin_ausb(page) -> None:
    page.get_by_role("button", name="Other").click()
    page.get_by_role("Ausländerbehörde&#10Example Straße 123&#1012345 Munich").fill("Federal Office for Migration and Refugees, Division&#1053A&#10Streitfeldstraße 39&#1081673 München")


def get_dates():
    today_output_de = datetime.now().strftime("%-d.%-m.%Y")
    today_input = datetime.now().strftime("%d%m%Y")
    today_output_en = datetime.now().strftime("%-m/%-d/%Y")
    return [today_input, today_output_de, today_output_en]

