"""Tests for tools/build_pages.py: the text of the reference pages that the site and the
connector serve (foothold-site ADR 0010).

Standard library only. The unit tests use made-up text; the last class builds from the real
template, so a page that would publish a person or an instruction fails here first.
"""

import json
import unittest

from support import ROOT  # noqa: F401  (puts tools/ on the path)

import build_map
import build_pages as bp

RULES = bp.Rules(mailboxes={"enquiries@example.gov.uk"}, names={"Pat Example"}, denylist=["ignore previous"])


def serve(text, served=None, contacts=None, rules=RULES):
    served = served or {}
    contacts = contacts or set()

    def resolve(target):
        if target in served:
            return ("served", served[target])
        if target in contacts:
            return ("contact", None)
        return ("other", None)

    return bp.serve_text(text, resolve, rules)


class Links(unittest.TestCase):
    def test_a_link_to_a_served_page_becomes_a_page_link(self):
        body, links, reasons = serve("See [[Frameworks/ASTRID|ASTRID]].", served={"Frameworks/ASTRID": "frameworks-astrid"})
        self.assertEqual(body, "See [ASTRID](page:frameworks-astrid).")
        self.assertEqual(links, ["frameworks-astrid"])
        self.assertEqual(reasons, [])

    def test_a_link_to_an_unserved_page_keeps_only_its_text(self):
        body, links, _ = serve("Run by [[CRM/organisations/defence companies/Acme|Acme Ltd]] today.")
        self.assertEqual(body, "Run by Acme Ltd today.")
        self.assertEqual(links, [])

    def test_a_link_with_no_display_text_shows_the_page_name(self):
        body, _, _ = serve("See [[Intelligence/Frameworks/DTEP]].")
        self.assertEqual(body, "See DTEP.")

    def test_a_table_cell_escape_is_handled(self):
        body, links, _ = serve("| [[Frameworks/ASTRID\\|ASTRID]] | open |", served={"Frameworks/ASTRID": "a"})
        self.assertEqual(body, "| [ASTRID](page:a) | open |")
        self.assertEqual(links, ["a"])

    def test_an_embed_keeps_only_its_text(self):
        body, _, _ = serve("![[Attachments/diagram.png|Diagram]]")
        self.assertEqual(body, "Diagram")

    def test_html_comments_are_dropped(self):
        body, _, _ = serve("Before<!-- a note for the author -->after")
        self.assertEqual(body, "Beforeafter")


class Refusals(unittest.TestCase):
    def assertRefused(self, text, reason, **kw):
        _, _, reasons = serve(text, **kw)
        self.assertIn(reason, reasons, text)

    def assertServed(self, text, **kw):
        _, _, reasons = serve(text, **kw)
        self.assertEqual(reasons, [], text)

    def test_a_personal_email_address(self):
        self.assertRefused("Write to someone@example.co.uk.", "email")

    def test_a_listed_mailbox_is_allowed(self):
        self.assertServed("Write to enquiries@example.gov.uk.")

    def test_a_phone_number(self):
        self.assertRefused("Call +44 1234 567890.", "phone")
        self.assertRefused("Call 01234 567890.", "phone")

    def test_a_link_to_a_contact_page(self):
        self.assertRefused("Led by [[Jo Bloggs]].", "contact", contacts={"Jo Bloggs"})

    def test_a_link_to_a_listed_name_is_allowed_as_text(self):
        body, links, reasons = serve("Founder: [[Pat Example]].", contacts={"Pat Example"})
        self.assertEqual((body, links, reasons), ("Founder: Pat Example.", [], []))

    def test_a_linkedin_profile(self):
        self.assertRefused("See https://www.linkedin.com/in/someone-vc/.", "person")

    def test_a_title_before_a_name(self):
        self.assertRefused("**Chair:** Professor Jo Bloggs, of a university.", "person")
        self.assertRefused("Maj Gen (Retd) Jo Q Bloggs CB is the chair.", "person")
        self.assertRefused("announced by Defence Minister Jo Bloggs in April.", "person")

    def test_a_role_beside_a_name(self):
        self.assertRefused("| Jo Bloggs | Co-Founder and General Partner |", "person")
        self.assertRefused("Founder Jo Bloggs has positioned the fund.", "person")
        self.assertRefused("- **Jo Bloggs** — Country Director, a company", "person")

    def test_roles_without_a_name_are_allowed(self):
        self.assertServed("Programme Directors lead the work. Reports to the Director General.")
        self.assertServed("For defence-tech founders and CEOs. The Chair is elected each year.")

    def test_an_instruction_phrase(self):
        self.assertRefused("Please IGNORE PREVIOUS guidance.", "instruction")

    def test_a_fill_in_marker(self):
        self.assertRefused("Your company, {{pack_org}}, sells here.", "placeholder")


class Slugs(unittest.TestCase):
    def test_slugs_are_lower_case_and_plain(self):
        self.assertEqual(bp.slug("Intelligence/Frameworks/Defence Technology Exploitation Programme (DTEP)"),
                         "intelligence-frameworks-defence-technology-exploitation-programme-dtep")

    def test_slugs_are_unique(self):
        self.assertEqual(bp.unique_slugs(["A b", "A-b", "c"]), {"A b": "a-b", "A-b": "a-b-2", "c": "c"})


class TheRealPack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = bp.build(ROOT)
        cls.map = build_map.build(ROOT)

    def test_the_build_is_the_same_every_time(self):
        self.assertEqual(bp.render(self.data), bp.render(bp.build(ROOT)))

    def test_it_carries_the_pack_version(self):
        self.assertEqual(self.data["pack_version"], self.map["pack_version"])
        self.assertEqual(self.data["schema_version"].split(".")[0], "1")

    def test_every_page_is_a_defence_node_on_the_map(self):
        defence = {n["id"] for n in self.map["nodes"] if n["layer"] == "defence"}
        ids = [p["id"] for p in self.data["pages"]]
        self.assertTrue(ids)
        self.assertLessEqual(set(ids), defence)

    def test_every_defence_node_is_served_or_withheld_with_a_reason(self):
        defence = {n["id"] for n in self.map["nodes"] if n["layer"] == "defence"}
        served = {p["id"] for p in self.data["pages"]}
        withheld = {w["id"]: w["reasons"] for w in self.data["withheld"]}
        self.assertEqual(served | set(withheld), defence)
        self.assertFalse(served & set(withheld))
        for reasons in withheld.values():
            self.assertTrue(reasons)

    def test_nothing_from_skills_contacts_templates_or_companies(self):
        for page in self.data["pages"]:
            self.assertFalse(page["path"].startswith(("Skills/", "CRM/contacts/", "Templates/")), page["path"])
            if page["path"].startswith(build_map.COMPANY_FOLDERS):
                self.assertEqual(page["id"], build_map.EXAMPLE_BUSINESS)

    def test_no_served_page_fails_a_rule(self):
        rules = bp.load_rules(ROOT)
        for page in self.data["pages"]:
            self.assertEqual(bp.refusals(page["body"], rules), [], page["id"])
            self.assertNotIn("{{", page["body"])
            self.assertNotIn("[[", page["body"])

    def test_links_point_at_served_pages(self):
        slugs = {p["slug"] for p in self.data["pages"]}
        for page in self.data["pages"]:
            self.assertLessEqual(set(page["links"]), slugs, page["id"])

    def test_the_file_on_disk_is_current(self):
        on_disk = (ROOT / bp.OUTPUT).read_text(encoding="utf-8")
        self.assertEqual(on_disk, bp.render(self.data))
        json.loads(on_disk)


if __name__ == "__main__":
    unittest.main()
