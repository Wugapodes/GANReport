import pytest

from ganreport.NomPage import NomPage


@pytest.mark.parametrize("heading", ["Errors", "New topic"])
def test_summary_skips_section_without_subsections(heading):
    page = NomPage(f"== {heading} ==\nSome text without a subheading.")
    page.parse()

    assert page.print_section_summary() == ""


def test_report_keeps_nominations_around_section_without_subsections(tmp_path):
    page = NomPage(
        "== History ==\n"
        "=== Ancient history ===\n"
        "{{GANentry|1=Pompeii|2=1}} [[User:Example]] 12:00, 1 March 2025 (UTC)\n"
        "== Errors ==\n"
        "A notice without a subheading.\n"
        "== Miscellaneous ==\n"
        "{{GANentry|1=Example|2=1}} [[User:Example]] 12:00, 2 March 2025 (UTC)"
    )
    page.parse()

    # Even a dry run reads and rotates the local backlog.
    (tmp_path / "beta_backlog_report.txt").write_text("Previous entry\n")
    report = page.write_report(write_mode="dryrun", archive_path=tmp_path)

    summary = report.split("== Summary ==\n", 1)[1]
    assert "2 nominations outstanding" in report
    assert "#Errors|" not in summary
    assert "#History|" in summary
    assert "#Ancient history|" in summary
    assert "#Miscellaneous|" in summary
