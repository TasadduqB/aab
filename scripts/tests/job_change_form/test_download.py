from playwright.sync_api import expect

from . import fill_new_form_termination, fill_personal_details, load_job_change_form, next_step, start_job_change, get_dates
from ..test_data import people
[today_input, today_output_de, today_output_en] = get_dates()
    # todo function progress / german / download
    # todo function progress / english / download

# todo 3: test that form downloads as expected

def test_download_buttons(page, browser):
    person = people[3]
    load_job_change_form(page)
    start_job_change(page)
    fill_new_form_termination(page, today_input)
    fill_personal_details(page, person)
    next_step(page)


    with page.expect_popup() as popup_info:
        page.get_by_role("button ", name=" Print ").click()

    popup = popup_info.value

    popup.wait_for_load_state()

    document_1 = popup.print()


# expect that it opens a



 #   expect(download_1).not_to_be_disabled()

