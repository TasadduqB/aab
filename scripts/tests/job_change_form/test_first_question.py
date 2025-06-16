from playwright.sync_api import expect
from ..job_change_form import next_step, previous_step, start_job_change, load_job_change_form, fill_new_form_proceed, fill_new_form_stop
import re


def test_proceed_to_form(page):
    load_job_change_form(page)
    start_job_change(page)
    fill_new_form_proceed(page)
    expect(page.get_by_label('I am changing jobs')).not_to_be_checked()
    expect(page.get_by_text('If you live in Berlin')).not_to_be_visible()

def test_stop(page):
    load_job_change_form(page)
    start_job_change(page)
    fill_new_form_stop(page)
    expect(page.get_by_label('I am changing jobs')).to_be_checked()
    expect(page.get_by_text('If you live in Berlin')).to_be_visible()
