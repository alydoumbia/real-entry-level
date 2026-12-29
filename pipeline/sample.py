"""Invented companies and postings, so the site can be previewed offline."""
import random
from datetime import date, timedelta

COMPANIES = [  # name, chance that a job is for experienced people
    ("Pinefall Robotics", .1), ("Quillbyte", .75), ("Northgate Silicon", .35), ("Tandem Orbit", .5), ("Marlowe Pay", .6), ("Cobalt Fern", .2),
    ("Sundial Motors", .4), ("Juniper Lane Games", 0), ("Oakmere Cloud", .3), ("Tidewell Health", .55), ("Lumenforge", .15), ("Basalt Systems", .85)]
PLACES = ["Irvine, CA", "Irvine, CA", "Los Angeles, CA", "San Diego, CA", "Costa Mesa, CA", "El Segundo, CA", "San Francisco, CA", "San Jose, CA", "Mountain View, CA",
          "Remote - US", "Remote - US", "San Francisco, CA; Remote - US", "Seattle, WA", "Austin, TX", "New York, NY", "Boston, MA"]
ROLES = {
    "Software": (["Software Engineer", "Frontend Developer", "Backend Software Engineer", "Full Stack Engineer", "Platform Engineer"],
                 ["Python and SQL", "React, TypeScript and HTML/CSS", "Java and Spring Boot", "REST APIs and FastAPI", "AWS and Docker", "Git and Linux", "Go or Rust", "PostgreSQL"]),
    "Hardware": (["Embedded Software Engineer", "FPGA Engineer", "Hardware Engineer", "Firmware Engineer", "Design Verification Engineer"],
                 ["Verilog or SystemVerilog", "C and C++", "FPGA tools such as Vivado", "I2C, SPI and UART", "PCB design in Altium", "an oscilloscope", "UVM", "Python", "RTOS and microcontrollers", "computer architecture"]),
    "ML": (["Machine Learning Engineer", "Data Scientist", "Data Engineer", "Data Analyst", "AI Engineer"],
           ["Python, Pandas and NumPy", "scikit-learn", "PyTorch", "SQL", "Spark", "Docker", "AWS", "machine learning", "Git"]),
}
TITLES = ["{} I", "Junior {}", "{}, New Grad", "Entry Level {}", "Associate {}", "{} (Early Career)"]
OK = ["0-2 years of professional experience", "Less than 2 years of industry experience", "BS in CS, CE, EE or a similar field; internship experience is welcome",
      "1+ years of experience, including internships", "Recent bachelor's degree. No professional experience needed"]
HIGH = ["{}+ years of professional experience", "At least {} years of industry experience building production systems", "Minimum {} years working in a similar role",
        "Bachelor's degree with {}+ years of experience, or a Master's with 1+ years"]


def sample_jobs(n=16, seed=11):
    rnd, out = random.Random(seed), []
    for company, rate in COMPANIES:
        for i in range(n):
            roles, skills = ROLES[rnd.choice(list(ROLES))]
            role = rnd.choice(roles)
            if i >= n - 3:
                title = f"{role} Intern, Summer 2027"
                ask = rnd.choice(["Currently enrolled in a CS, CE or EE degree", "Must be returning to school after the internship", "Open to recent graduates"])
            elif i >= n - 5:
                title, ask = role, rnd.choice(["1+ years of experience", "2+ years of hands-on experience"])
            else:
                hard = rnd.random() < rate
                title = role if hard else rnd.choice(TITLES).format(role)
                ask = rnd.choice(HIGH).format(rnd.choice([3, 3, 4, 5])) if hard else rnd.choice(OK + ["2+ years of relevant experience"])
            picks = rnd.sample(skills, 4)
            body = (f"<p>{company} has served customers for over 10 years.</p><h3>What you'll need</h3><ul><li>{ask}</li>"
                    + "".join(f"<li>Comfort with {s}</li>" for s in picks[:3])
                    + f"</ul><h3>Nice to have</h3><ul><li>Exposure to {picks[3]}</li><li>4+ years of experience with large codebases</li></ul>")
            out.append({"id": f"sample-{len(out)}", "company": company, "title": title, "location": rnd.choice(PLACES), "description": body, "url": "",
                        "posted": (date.today() - timedelta(days=rnd.randint(0, 45))).isoformat()})
    return out
