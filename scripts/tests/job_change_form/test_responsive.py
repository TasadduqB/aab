from datetime import datetime, timedelta
from . import fill_new_form_job_change, fill_new_form_termination, get_dates, load_job_change_form, next_step, select_english, start_job_change
[today_input, today_output_de, today_output_en] = get_dates()
from playwright.sync_api import expect



# done test that if user goes back and changes data, the form updates correctly in both German / English versions

def test_responsive_job_switch(page):
    load_job_change_form(page)
    start_job_change(page)
    fill_new_form_job_change(page, today_input)
    expect(page.get_by_label('I am changing jobs')).to_be_checked()
    expect(page.get_by_text('If you live in Berlin')).to_be_visible()


def test_last_day_switch(page) -> None:
        load_job_change_form(page)
        start_job_change(page)
        add_week = datetime.now() + timedelta(weeks=1)
        add_week_output = add_week.strftime("%-d.%-m.%Y")
        add_week_input = add_week.strftime("%d%m%Y")
        fill_new_form_termination(page, add_week_input)
        next_step(page)
        expect(page.get_by_text(f"Mein letzter Arbeitstag ist am {add_week_output}.")).to_be_visible()
        select_english(page)
        expect(page.get_by_text(f"My last day of work is on {add_week_output}.")).to_be_visible()