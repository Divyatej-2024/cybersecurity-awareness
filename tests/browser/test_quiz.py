from playwright.sync_api import Page, expect

def test_quiz_score_and_restart(page: Page):
    page.goto("http://127.0.0.1:8080/")
    next_button = page.get_by_role("button", name="Next")
    expect(next_button).to_be_disabled()
    answers = page.evaluate("questions.map(q => q.correctAnswer)")
    assert len(answers) == 10
    for answer in answers:
        page.get_by_role("radio", name=answer, exact=True).check()
        expect(next_button).to_be_enabled()
        next_button.click()
    expect(page.get_by_role("status")).to_contain_text("10 out of 10")
    expect(next_button).to_be_disabled()
    page.get_by_role("button", name="Try again").click()
    expect(next_button).to_be_disabled()
    expect(page.get_by_role("radio")).to_have_count(4)
