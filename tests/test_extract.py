import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "pipeline"))
from extract import SKILLS, merge, process, regions, to_lines, years_asked  # noqa: E402


def years(text):
    return years_asked(to_lines(text))[:2]


class Years(unittest.TestCase):
    def test_required(self):
        for text, want in [
            ("3+ years of experience in Python", 3), ("0-2 years of professional experience", 0), ("At least five years of industry experience", 5),
            ("Less than 2 years of experience", 0), ("2 to 4 years of experience", 2), ("three (3) years of experience", 3),
            ("Bachelor's with 3+ years of experience, or a Master's with 1+ years", 3), ("BS and 2 years of experience or PhD", 2),
            ("We have been building software for over 10 years", None), ("Our team has 40 years of experience", None),
            ("Bachelor's degree in engineering; OR 2+ years of professional experience in lieu of a degree", 0), ("3+ years in platform security", 3),
            ("Bachelor's or Master's degree and 3+ years of experience", 3), ('<p class="[&>p]:inline">1+ years of experience</p>', 1),
            ("Bachelor's degree in science, or a STEM discipline and 1+ years of experience; or 3+ years of experience in lieu of a degree", 1),
            ("5+ years of experience in engineering, ideally at a startup", 5), ("3+ years of experience, with Go strongly preferred", 3),
            ("Ideally 3+ years of experience with Rust", None), ("4+ years delivering production systems", 4),
            ("A 4-year degree and hands-on experience", None), ("3+ years of experience.&nbsp;1+ years working in Go", 3)]:
            self.assertEqual(years(text)[0], want, text)

    def test_preferred(self):
        self.assertEqual(years("5+ years of experience preferred"), (None, 5))
        self.assertEqual(years("<h3>Requirements</h3><li>1+ years of experience</li><h3>Nice to have</h3><li>4+ years of experience with AWS</li>"), (1, 4))


class Places(unittest.TestCase):
    def test_regions(self):
        for text, want in [
            ("Irvine, CA", ["Southern California"]), ("San Francisco, CA; Remote - US", ["Bay Area", "Remote (US)"]), ("Fresno, CA", ["California (other)"]),
            ("Bengaluru, IN", []), ("Remote - Canada", []), ("New York, NY", ["New York"]), ("US-Remote", ["Remote (US)"]), ("Seattle", ["Washington"]), ("San Francisco, Seattle, New York", ["Bay Area", "Washington", "New York"])]:
            self.assertEqual(regions(text), want, text)


class Jobs(unittest.TestCase):
    def job(self, title, text, loc="Irvine, CA"):
        return process({"id": title + loc, "company": "X", "title": title, "location": loc, "description": text, "url": "", "posted": ""})

    def test_kinds(self):
        for title, text, want in [
            ("Software Engineer, New Grad", "BS degree", "grad"), ("Software Engineer", "2+ years of experience", "stretch"),
            ("Software Engineer Intern, Summer 2027", "Currently enrolled in a BS", "intern"), ("Hardware Co-op", "", "intern")]:
            self.assertEqual(self.job(title, text)["kind"], want, title)
        for title, text in [("Software Engineer", "5+ years of experience"), ("Junior Developer", "4+ years of experience"), ("Senior Software Engineer", "1+ years of experience"),
                            ("Sr. Software Engineer I", "1+ years of experience"), ("Associate Account Executive", ""), ("Structural Welder (Launch Hardware)", "1+ years of experience"),
                            ("Internal Tools Software Engineer", "")]:
            self.assertIsNone(self.job(title, text), title)

    def test_interns(self):
        for title, text, term, school in [
            ("ML Intern (Summer 2027)", "You must be returning to school after the internship", "Summer 2027", "return"),
            ("2027 Summer Intern, Software", "Must be currently enrolled in a degree", "Summer 2027", "enrolled"),
            ("Software Engineering Intern (Grad Year: Spring 2028)", "", "", ""),
            ("Firmware Intern (Summer 2027)", "Expected to graduate between Fall 2027 and Summer 2028", "Summer 2027", "return"),
            ("Firmware Intern (Summer 2027)", "Currently enrolled, graduating by June 2028", "Summer 2027", "enrolled"),
            ("Firmware Intern (Winter 2027)", "Undergraduate student or recent graduate", "Winter 2027", "grads")]:
            j = self.job(title, text)
            self.assertEqual((j["term"], j["school"]), (term, school), title + text)

    def test_degree(self):
        self.assertEqual(self.job("Software Intern", "Currently pursuing a PhD in Computer Science")["degree"], "PhD")
        self.assertEqual(self.job("Software Intern", "Currently pursuing a BS, MS or PhD")["degree"], "")
        self.assertEqual(self.job("Data Scientist", "1+ years of experience and a Master's degree")["degree"], "Master's")

    def test_merge(self):
        got = merge([self.job("Software Engineer I", ""), self.job("Software Engineer I", "", "Seattle, WA")])
        self.assertEqual([p["at"] for p in got[0]["places"]], ["Irvine, CA", "Seattle, WA"])

    def test_projects_count(self):
        self.assertTrue(self.job("Electrical Hardware Engineer", "1+ years of experience designing circuits (internships and clubs apply)")["projects"])

    def test_skills(self):
        hit = lambda t: [n for n, rx in SKILLS.items() if rx.search(t)]
        self.assertEqual(hit("Java"), ["Java"])
        self.assertEqual(hit("C, C++"), ["C++", "C"])
        self.assertEqual(hit("go to market"), [])


if __name__ == "__main__":
    unittest.main()
