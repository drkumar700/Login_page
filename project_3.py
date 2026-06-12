#BBD
from behave import given, when, then
from playwright.sync_api import sync_playwright, expect


@given("I open the testautomationpractice site")
def step_open_site(context):
    context.pw = sync_playwright().start()
    context.browser = context.pw.chromium.launch(headless=False)
    context.context = context.browser.new_context()
    context.page = context.context.new_page()
    context.page.goto("https://testautomationpractice.blogspot.com/", wait_until="domcontentloaded")


@when("I fill the personal details")
def step_fill_personal_details(context):
    page = context.page

    # NOTE: for XPath, use "xpath=..." (or locator("//..."))
    page.locator("xpath=//*[@id='name']").fill("Raju kumar")
    page.fill("#email", "dudekularajukumar@gmail.com")
    page.locator("xpath=//*[@id='phone']").fill("9515239736")
    page.fill("textarea", "jammalamadugu,produtur,kapada")


@when('I select gender "{gender}"')
def step_select_gender(context, gender):
    page = context.page
    if gender.lower() == "male":
        page.click("#male")
    elif gender.lower() == "female":
        page.click("#female")
    else:
        raise ValueError(f"Unknown gender: {gender}")


@when("I set date fields")
def step_set_date_fields(context):
    page = context.page
    page.fill("#datepicker", "9/8/2003")
    page.locator("xpath=//*[@id='txtDate']").fill("6/4/2992")
    page.fill("#start-date", "3/5/2004")
    page.locator("xpath=//*[@id='end-date']").fill("4/5/1990")


@when("I submit the form")
def step_submit_form(context):
    context.page.click("#submit-btn")


@then("the form submission is attempted")
def step_form_submitted(context):
    # Light assertion: page is still open and has a title
    assert context.page.title() is not None


@when('I fill input1 with "{text}" and click button1')
def step_input1(context, text):
    page = context.page
    page.fill("#input1", text)
    page.click("#btn1")


@when('I fill input2 with "{text}" and click button2')
def step_input2(context, text):
    page = context.page
    page.fill("#input2", text)
    page.click("#btn2")


@when('I fill input3 with "{text}" and click button3')
def step_input3(context, text):
    page = context.page
    page.fill("#input3", text)
    page.click("#btn3")


@then("the buttons actions are attempted")
def step_buttons_done(context):
    assert context.page.url.startswith("https://testautomationpractice.blogspot.com/")


def after_scenario(context, scenario):
    # Behave hook style cleanup if you prefer hooks.py; kept here simple.
    try:
        context.context.close()
        context.browser.close()
        context.pw.stop()
    except Exception:
        pass