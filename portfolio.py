"""
Professional portfolio script for printing and exporting portfolio information.
Edit the fields below to personalize your details.
"""
from datetime import date
import json

portfolio = {
    "name": "Abdulmalik",
    "title": "IT Support Specialist",
    "summary": (
        "Practical IT Support professional with experience troubleshooting hardware and software, "
        "performing system administration tasks, and providing exceptional end-user support. "
        "Comfortable working in fast-paced environments and learning new technologies quickly."
    ),
    "contact": {
        "email": "youremail@example.com",
        "phone": "+1234567890",
        "github": "https://github.com/Abdulmalik-Mz",
        "linkedin": "https://www.linkedin.com/in/your-profile"
    },
    "skills": [
        "Troubleshooting",
        "System Administration (Linux & Windows)",
        "Technical Support",
        "Active Directory",
        "Networking (TCP/IP, DHCP, DNS)",
        "Scripting (Python, Bash)",
        "Customer Service"
    ],
    "projects": [
        {
            "name": "Helpdesk Automation Tool",
            "description": "A Python script that automates common helpdesk tasks, creates and updates tickets, and collects system diagnostics from client machines.",
            "technologies": ["Python", "SQLite", "SMTP"],
            "link": "https://github.com/Abdulmalik-Mz/helpdesk-automation"
        },
        {
            "name": "System Inventory",
            "description": "Tool to scan and report hardware/software inventory across a small network, producing CSV and JSON reports for asset tracking.",
            "technologies": ["Python", "PSUtil", "CSV"],
            "link": "https://github.com/Abdulmalik-Mz/system-inventory"
        },
        {
            "name": "Personal Portfolio Website",
            "description": "A simple, responsive portfolio website showcasing projects, experience, and contact information.",
            "technologies": ["HTML", "CSS", "JavaScript"],
            "link": "https://github.com/Abdulmalik-Mz/portfolio-website"
        }
    ],
    "experience": [
        {
            "company": "Example Company",
            "role": "IT Support Specialist",
            "start": "2022-06",
            "end": "Present",
            "responsibilities": [
                "Provide first- and second-line technical support to 100+ users.",
                "Manage user accounts and permissions using Active Directory.",
                "Troubleshoot hardware, software, and network issues to resolution.",
                "Develop small automation scripts to speed up repetitive tasks."
            ]
        },
        {
            "company": "Internship Co.",
            "role": "IT Support Intern",
            "start": "2021-01",
            "end": "2021-12",
            "responsibilities": [
                "Assisted with desktop imaging and deployment.",
                "Maintained inventory records and updated documentation.",
                "Responded to support tickets and escalated complex issues."
            ]
        }
    ],
    "education": [
        {
            "institution": "University Name",
            "degree": "B.Sc. Computer Science",
            "start": "2018",
            "end": "2022",
            "notes": "Relevant coursework: Networks, Operating Systems, Databases"
        }
    ]
}


def print_section(title):
    print("\n" + title)
    print("-" * len(title))


def print_portfolio(p):
    print_section("About")
    print(f"{p['name']} — {p['title']}")
    print(p['summary'])

    print_section("Contact")
    for k, v in p["contact"].items():
        print(f"{k.capitalize()}: {v}")

    print_section("Skills")
    print(", ".join(p["skills"]))

    print_section("Projects")
    for proj in p["projects"]:
        print(f"\n{proj['name']}")
        print(f"  Description: {proj['description']}")
        print(f"  Technologies: {', '.join(proj['technologies'])}")
        if proj.get("link"):
            print(f"  Link: {proj['link']}")

    print_section("Experience")
    for exp in p["experience"]:
        period = f"{exp['start']} - {exp['end']}"
        print(f"\n{exp['role']} @ {exp['company']} ({period})")
        for r in exp['responsibilities']:
            print(f"  - {r}")

    print_section("Education")
    for ed in p["education"]:
        print(f"{ed['degree']}, {ed['institution']} ({ed['start']} - {ed['end']})")
        if ed.get("notes"):
            print(f"  {ed['notes']}")


def export_json(p, filename=None):
    if filename is None:
        filename = f"portfolio_{date.today().isoformat()}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(p, f, indent=2, ensure_ascii=False)
    print(f"Exported portfolio to {filename}")


if __name__ == "__main__":
    print_portfolio(portfolio)
    # Uncomment to export to JSON:
    # export_json(portfolio)
