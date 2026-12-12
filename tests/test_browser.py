"""Run against npm run dev with Python Playwright and Chromium."""
import csv
import json
import os
import re

from playwright.sync_api import expect, sync_playwright


BASE = os.environ.get("TEST_URL", "http://127.0.0.1:3000")
VIEWS = (
    ("Overview", "Assessment command centre"),
    ("Engagement scope", "Engagement & scoping"),
    ("Data register", "Data mapping register"),
    ("Website evidence", "Website evidence collection"),
    ("Evidence library", "Evidence library"),
    ("Assessment matrix", "Assessment matrix"),
    ("Gaps & roadmap", "Gaps, evidence requests & roadmap"),
    ("Review & reports", "Review & export"),
)


def visit(page, name):
    link = page.get_by_role("navigation", name="Workspace").get_by_role("link", name=name, exact=True)
    link.click()
    expect(link).to_have_attribute("aria-current", "page")
    expect(page.get_by_role("heading", level=1, name=dict(VIEWS)[name], exact=True)).to_be_visible()


def panel(page, name):
    heading = page.get_by_role("heading", name=name, exact=True)
    return page.locator("section").filter(has=heading)


def save(dialog):
    dialog.get_by_role("button", name="Save", exact=True).click()
    expect(dialog).to_have_count(0)


def matrix_rows(page, control):
    page.get_by_label("Search requirements").fill(control)
    page.get_by_role("button", name="Apply").click()
    return page.get_by_role("row").filter(has=page.get_by_role("button", name=re.compile(f"^{control} ·")))


def export(page, name, suffix):
    with page.expect_download() as event:
        page.get_by_role("button", name=name, exact=True).click()
    download = event.value
    assert download.suggested_filename.endswith(suffix)
    return download.path()


def verify_workbench(page, width):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(BASE)
    expect(page.get_by_role("heading", name="Assessment command centre")).to_be_visible()
    expect(page.get_by_text("46.3/100", exact=True)).to_be_visible()
    expect(page.get_by_text("50.3%", exact=True)).to_be_visible()
    for name, _ in VIEWS:
        visit(page, name)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, name)

    skip = page.get_by_role("link", name="Skip to content")
    skip.focus()
    page.keyboard.press("Enter")
    expect(page.get_by_role("main")).to_be_focused()
    expect(page).to_have_url(re.compile(r"#report$"))

    visit(page, "Website evidence")
    with page.expect_response(lambda response: response.url.endswith("/api/sample") and response.ok):
        page.get_by_role("button", name="Run sample capture").click()
    expect(page.get_by_text("SYNTHETIC SNAPSHOT EXERCISE.", exact=False)).to_be_visible()
    for url in ("https://maplestack.example/trial", "https://maplestack.example/privacy"):
        expect(page.get_by_role("heading", name=url, exact=True)).to_be_visible()
    candidate = page.locator(".item").filter(has_text="telephone field metadata")
    candidate.get_by_role("button", name="Link evidence").click()
    dialog = page.get_by_role("dialog", name="Record evidence")
    expect(dialog.get_by_role("combobox", name="Subject", exact=True)).to_have_value("ACT-01")
    expect(dialog.get_by_role("combobox", name="Control / scope", exact=True)).to_have_value("N02")
    expect(dialog.get_by_role("combobox", name="Evidence type", exact=True)).to_have_value("web")
    save(dialog)
    visit(page, "Evidence library")
    expect(page.get_by_role("row").filter(has_text="telephone field metadata")).to_contain_text("Trial registration")

    visit(page, "Assessment matrix")
    access = matrix_rows(page, "TC01").filter(has_text="Account database")
    expect(access).to_contain_text("2/3 maturity")
    expect(access.get_by_text("Medium", exact=True)).to_be_visible()
    trial = matrix_rows(page, "N02").filter(has_text="Trial registration")
    trial.get_by_role("button", name="Review", exact=True).click()
    dialog = page.get_by_role("dialog", name=re.compile(r"^N02 ·"))
    expect(dialog.get_by_role("checkbox", name="web · https://maplestack.example/trial")).to_be_visible()
    dialog.get_by_role("button", name="Cancel").click()

    contracts = matrix_rows(page, "V01")
    expect(contracts).to_have_count(2)
    analytics = contracts.filter(has_text="Product analytics")
    expect(analytics.get_by_text("gap", exact=True)).to_be_visible()
    expect(analytics.get_by_text("High", exact=True)).to_be_visible()

    visit(page, "Gaps & roadmap")
    findings = panel(page, "Reviewed gaps and partial controls")
    finding = findings.get_by_role("row").filter(has_text="Analytics vendor agreement is an unsigned draft")
    expect(finding.get_by_text("High", exact=True)).to_be_visible()
    expect(finding).to_contain_text("9/9")
    task = panel(page, "Remediation / evidence-request queue").get_by_role("row").filter(
        has_text=re.compile(r"Valid processor contract.*Product analytics", re.S)
    )
    expect(task).to_contain_text("30-day planning target")
    task.get_by_role("button", name="Plan", exact=True).click()
    dialog = page.get_by_role("dialog", name=re.compile(r"^Plan action"))
    dialog.get_by_label("Owner").fill("Demo procurement team")
    dialog.get_by_label("Target date").fill("2027-01-12")
    dialog.get_by_role("combobox", name="Task state", exact=True).select_option("In progress")
    dialog.get_by_label("Implementation note", exact=False).fill("Check the fictional signed copy")
    save(dialog)
    expect(task).to_contain_text("Demo procurement team")
    expect(task).to_contain_text("2027-01-12")
    expect(task).to_contain_text("In progress")

    visit(page, "Evidence library")
    page.get_by_role("button", name="Add evidence", exact=True).click()
    dialog = page.get_by_role("dialog", name="Record evidence")
    dialog.get_by_role("combobox", name="Subject", exact=True).select_option("ACT-02")
    dialog.get_by_role("combobox", name="Control / scope", exact=True).select_option("V01")
    dialog.get_by_label("Source / URL").fill("Fictional signed contract v2")
    dialog.get_by_label("What it shows / limitations").fill("Synthetic replacement agreement has both signatures.")
    save(dialog)

    visit(page, "Assessment matrix")
    analytics.get_by_role("button", name="Review", exact=True).click()
    dialog = page.get_by_role("dialog", name=re.compile(r"^V01 ·"))
    dialog.get_by_role("combobox", name="Reviewer decision", exact=True).select_option("supported")
    dialog.get_by_label("Decision rationale").fill("Reviewed the fictional replacement signed contract.")
    dialog.get_by_role("checkbox", name="internal · Fictional signed contract v2", exact=True).check()
    save(dialog)
    expect(analytics.get_by_text("supported", exact=True)).to_be_visible()
    expect(analytics.get_by_text("High", exact=True)).to_have_count(0)
    visit(page, "Gaps & roadmap")
    expect(finding).to_have_count(0)
    expect(task).to_have_count(0)

    visit(page, "Review & reports")
    page.get_by_role("button", name="Record sign-off").click()
    dialog = page.get_by_role("dialog", name="Simulated sign-off")
    dialog.get_by_label("Reviewer name").fill("Release reviewer")
    dialog.get_by_label("Limitations and decision rationale").fill("Fictional evidence only.")
    save(dialog)
    expect(page.get_by_text(re.compile(r"^Release reviewer ·"))).to_be_visible()
    page.get_by_role("button", name="Save summary snapshot").click()
    snapshots = panel(page, "Assessment snapshots")
    expect(snapshots.get_by_role("row")).to_have_count(2)
    page.reload()
    expect(snapshots.get_by_role("row")).to_have_count(2)
    expect(page.get_by_text(re.compile(r"^Release reviewer ·"))).to_be_visible()

    with export(page, "Control matrix CSV", ".csv").open(encoding="utf-8", newline="") as file:
        csv_rows = list(csv.DictReader(file))
    assert len(csv_rows) == 66
    reviewed = [row for row in csv_rows if row["Control"] == "V01" and row["Subject"] == "Product analytics"]
    assert len(reviewed) == 1 and reviewed[0]["Status"] == "supported"
    assert reviewed[0]["Risk"] == "" and reviewed[0]["Evidence IDs"]
    report = json.loads(export(page, "Full report JSON", ".json").read_text())
    result = next(row for row in report["report"]["rows"] if row["key"] == "V01|ACT-02")
    assert result["status"] == "supported" and result["risk"] is None
    assert "V01|ACT-02" not in report["workspace"]["snapshots"][0]["gapKeys"]
    assert report["workspace"]["actions"]["V01|ACT-02"]["owner"] == "Demo procurement team"
    assert any(record["locator"] == "Fictional signed contract v2" and record["id"] in result["evidenceIds"]
               for record in report["workspace"]["evidence"])
    page.evaluate("window.print = () => { window.printRequested = true; }")
    page.get_by_role("button", name="Print / Save PDF").click()
    assert page.evaluate("window.printRequested")
    page.emulate_media(media="print")
    expect(page.get_by_role("navigation", name="Workspace")).to_be_hidden()
    expect(page.get_by_role("heading", name="Report matrix", exact=True)).to_be_visible()
    assert page.pdf(format="A4").startswith(b"%PDF")
    page.emulate_media(media="screen")

    visit(page, "Engagement scope")
    activity = page.get_by_role("row").filter(has_text="Trial registration")
    activity.get_by_role("button", name="Edit scope").click()
    dialog = page.get_by_role("dialog", name=re.compile(r"^Review applicability · Trial registration"))
    dialog.get_by_label("Rationale for these scope decisions").fill("   ")
    dialog.get_by_role("button", name="Save", exact=True).click()
    expect(dialog.get_by_role("alert")).to_have_text("Reviewed decisions require a scope rationale.")
    dialog.get_by_label("Rationale for these scope decisions").fill("Synthetic scope updated after intake.")
    dialog.get_by_role("combobox", name="Children’s data in scope", exact=True).select_option("yes")
    save(dialog)
    visit(page, "Assessment matrix")
    expect(matrix_rows(page, "K01").filter(has_text="Trial registration").get_by_text("yes", exact=True)).to_be_visible()
    expect(matrix_rows(page, "N02").filter(has_text="Trial registration").get_by_text("needs review", exact=True)).to_be_visible()
    expect(matrix_rows(page, "V01").filter(has_text="Product analytics").get_by_text("supported", exact=True)).to_be_visible()

    visit(page, "Data register")
    page.get_by_role("button", name="Analytics event delivery", exact=True).click()
    dialog = page.get_by_role("dialog", name="Edit Data flows")
    dialog.get_by_role("combobox", name="Reconciliation", exact=True).select_option("Unreviewed")
    save(dialog)
    expect(panel(page, "Mapping quality gate")).to_contain_text("Analytics event delivery: flow not yet reconciled.")
    visit(page, "Assessment matrix")
    expect(matrix_rows(page, "V01").filter(has_text="Product analytics").get_by_text("needs review", exact=True)).to_be_visible()
    access = matrix_rows(page, "TC01").filter(has_text="Account database")
    expect(access.get_by_text("needs review", exact=True)).to_be_visible()
    expect(access.get_by_text("2/3 maturity", exact=True)).to_have_count(0)
    visit(page, "Review & reports")
    expect(page.get_by_text("No current sign-off", exact=True)).to_be_visible()
    page.get_by_role("button", name="Record sign-off").click()
    dialog = page.get_by_role("dialog", name="Simulated sign-off")
    dialog.get_by_label("Reviewer name").fill("Release reviewer")
    dialog.get_by_label("Limitations and decision rationale").fill("Fictional evidence only.")
    dialog.get_by_role("button", name="Save", exact=True).click()
    expect(dialog.get_by_role("alert")).to_have_text("Resolve mapping issues before sign-off.")
    dialog.get_by_role("button", name="Cancel").click()

    visit(page, "Assessment matrix")
    organization = matrix_rows(page, "S01").filter(has_text="MapleStack Cloud")
    organization.get_by_role("button", name="Review", exact=True).click()
    dialog = page.get_by_role("dialog", name=re.compile(r"^S01 ·"))
    expect(dialog.get_by_text("Current result: needs_review", exact=False)).to_be_visible()
    save(dialog)
    expect(organization.get_by_text("supported", exact=True)).to_be_visible()

    visit(page, "Engagement scope")
    page.get_by_role("button", name="Edit engagement").click()
    dialog = page.get_by_role("dialog", name="Edit engagement")
    dialog.get_by_label("Assessment date").fill("2026-12-11")
    dialog.get_by_role("button", name="Save", exact=True).click()
    expect(dialog.get_by_role("alert")).to_have_text("Date precedes recorded evidence.")
    dialog.get_by_label("Assessment date").fill("2026-12-12")
    dialog.get_by_label("Organization").fill("MapleStack Release Exercise")
    save(dialog)
    page.reload()
    expect(page.get_by_role("heading", name="MapleStack Release Exercise")).to_be_visible()
    expect(page.get_by_role("row").filter(has_text="Trial registration").get_by_text("10", exact=True)).to_be_visible()
    visit(page, "Assessment matrix")
    organization = matrix_rows(page, "S01").filter(has_text="MapleStack Release Exercise")
    expect(organization.get_by_text("needs review", exact=True)).to_be_visible()
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


if __name__ == "__main__":
    executable = os.environ.get("TEST_CHROMIUM")
    options = {"executable_path": executable} if executable else {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True, **options)
        for width in (1440, 390):
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.set_default_timeout(5000)
            verify_workbench(page, width)
            print(f"PASS: workbench release workflow at {width} × 900", flush=True)
            page.close()
        browser.close()
