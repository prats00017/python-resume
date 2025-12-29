from flask import Flask, render_template, send_file
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)

# =======================
# RESUME DATA
# =======================

resume = {
    "name": "Prateek Gupta",
    "title": "Python, Cybersecurity & AI Literacy Enthusiast",

    "contact": {
        "location": "Rohini, New Delhi",
        "email": "guptaprats0017@gmail.com",
        "phone": "7042141655"
    },

    "profile": {
        "text": (
            "I am an MCA student with strong interest in Python development, cybersecurity, "
            "and modern AI-assisted workflows. I enjoy solving real-world problems using "
            "automation, security monitoring, and structured thinking."
        ),
        "explanation": (
            "This section highlights my practical mindset and focus on applying technology "
            "to real problems rather than limiting myself to theory."
        )
    },

    "skills": [
        {"name": "Python", "explanation": "Backend development, automation, scripting, and logic building."},
        {"name": "AI Literacy & Prompt Engineering",
         "explanation": "Crafting effective prompts, refining outputs, validating results, and ethical AI usage."},
        {"name": "SIEM (ELK Stack)", "explanation": "Log analysis, dashboards, alerts, and SOC-style monitoring."},
        {"name": "Cybersecurity Fundamentals", "explanation": "Threats, monitoring, SOC concepts, and risk awareness."},
        {"name": "MySQL", "explanation": "Database design, queries, and Python integration."},
        {"name": "Linux Basics", "explanation": "Working with Linux systems used in servers and security labs."}
    ],

    "ai_literacy": {
        "overview": (
            "I use AI tools as an intelligent assistant for learning, coding, documentation, "
            "and debugging. My focus is on precise prompting and validating outputs."
        ),
        "key_points": [
            "Writing structured prompts",
            "Iterative prompt refinement",
            "AI-assisted debugging and documentation",
            "Understanding AI limitations and ethics"
        ],
        "prompt_examples": [
            {
                "prompt": "Explain SIEM log correlation like I am preparing for a SOC interview.",
                "why": "Shows structured learning through AI."
            },
            {
                "prompt": "Refactor this Python function for readability and efficiency.",
                "why": "Demonstrates AI-assisted coding."
            },
            {
                "prompt": "Why does my Flask app exit immediately after running?",
                "why": "Logical debugging using AI."
            }
        ]
    },

    "projects": [
        {
            "name": "SIEM Log Analysis with ELK Stack",
            "description": "Built dashboards, analyzed logs, and configured alerts.",
            "explanation": "Demonstrates SOC-style monitoring and security event analysis.",
            "what_i_learned": [
                "Log ingestion",
                "Security dashboards",
                "Alert-based response"
            ]
        },
        {
            "name": "Bank Management System",
            "description": "Python and SQL-based application for managing accounts.",
            "explanation": "Shows structured Python coding and database integration.",
            "what_i_learned": [
                "Python modular design",
                "SQL integration",
                "Data validation"
            ]
        }
    ],

    "certifications": [
        {"name": "Tata Cybersecurity Analyst Job Simulation",
         "explanation": "Exposure to analyst workflows."},
        {"name": "CyberZero Cybersecurity Internship (45 Days)",
         "explanation": "Hands-on cybersecurity training."},
        {"name": "IBM Agentic AI: From Learner to Builder",
         "explanation": "Understanding AI systems and applications."}
    ]
}

# =======================
# ROUTES
# =======================

@app.route("/")
def home():
    return render_template("resume.html", resume=resume)


@app.route("/download")
def download_pdf():
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    x = 50
    y = height - 50

    def draw(text, step=14):
        nonlocal y
        c.drawString(x, y, text)
        y -= step
        if y < 50:
            c.showPage()
            y = height - 50

    # ===== HEADER =====
    draw(resume["name"], 22)
    draw(resume["title"], 18)
    draw(
        f'{resume["contact"]["location"]} | '
        f'{resume["contact"]["email"]} | '
        f'{resume["contact"]["phone"]}'
    )
    draw("")

    # ===== PROFILE =====
    draw("WHO I AM", 18)
    draw(resume["profile"]["text"])
    draw("")

    # ===== SKILLS =====
    draw("SKILLS", 18)
    for s in resume["skills"]:
        draw(f'- {s["name"]}: {s["explanation"]}')
    draw("")

    # ===== AI LITERACY =====
    draw("AI LITERACY & PROMPTING", 18)
    draw(resume["ai_literacy"]["overview"])
    for p in resume["ai_literacy"]["key_points"]:
        draw(f'- {p}')
    draw("")

    draw("PROMPT EXAMPLES", 16)
    for ex in resume["ai_literacy"]["prompt_examples"]:
        draw(f'Prompt: {ex["prompt"]}')
        draw(f'Why: {ex["why"]}')
        draw("")

    # ===== PROJECTS =====
    draw("PROJECTS", 18)
    for pr in resume["projects"]:
        draw(pr["name"], 16)
        draw(pr["description"])
        draw(pr["explanation"])
        for w in pr["what_i_learned"]:
            draw(f'- {w}')
        draw("")

    # ===== CERTIFICATIONS =====
    draw("CERTIFICATIONS", 18)
    for ctf in resume["certifications"]:
        draw(f'- {ctf["name"]}: {ctf["explanation"]}')

    c.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Prateek_Gupta_Resume.pdf",
        mimetype="application/pdf"
    )


@app.route("/terminal")
def terminal():
    return """
<pre style='background:black;color:lime;padding:20px'>
$ whoami
Prateek Gupta

$ skills
Python | Cybersecurity | AI Literacy

$ philosophy
Explain. Automate. Validate.

$ exit
</pre>
"""


if __name__ == "__main__":
    app.run(debug=True)
