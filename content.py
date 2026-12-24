
"""All the words on the site. Edit this file; no HTML changes needed.

Strings starting with "[" are placeholders highlighted on the page.
"""

PROFILE = {
    "name": "Diksha",
    "full_name": "Diksha Gopinathan",
    "role": "Computer Science Engineer",
    "focus": "Cybersecurity | Privacy Engineering | Software Development",
    "tagline": "Building secure systems. Exploring the intersection of "
               "technology, privacy and innovation.",
    "college": "B.S. Abdur Rahman Crescent Institute of Science and Technology",
    "degree": "B.Tech Computer Science Engineering",
    "cgpa": "9.09",
    "years": "2024 to 2028",
    "city": "Chennai, India",
    "email": "dikshugopi07@gmail.com",
    "linkedin": "https://www.linkedin.com/in/diksha-gopinathan-8a3a98320",
"github": "https://github.com/Diksha22-gg",
    "resume_url": "",
}


ABOUT = {
    "lead": "I'm a Computer Science Engineering student passionate about "
            "building technology and understanding how to make digital "
            "systems more secure, private and reliable.",

    "parts": [
        (
            "Journey",
            "My journey in computer science involves exploring "
            "programming, software development, cybersecurity and "
            "hands-on technical projects. I enjoy learning by "
            "building, experimenting and solving problems."
        ),

        (
            "Privacy",
            "I'm particularly interested in privacy-preserving "
            "technologies and cryptography. My work on fingerprint "
            "comparison and range proofs introduced me to the idea "
            "of verifying information without unnecessarily exposing "
            "sensitive data."
        ),

        (
            "Direction",
            "I'm working towards a career in cybersecurity, "
            "with interests in ethical hacking, penetration "
            "testing, privacy engineering and secure software "
            "development. I'm continuously developing my skills "
            "through projects and practical learning."
        ),
    ],
}


# Levels: 1 = learning, 2 = practising, 3 = comfortable.

SKILLS = [
    (
        "Programming",
        [
            ("Python", 2),
            ("JavaScript", 1),
            ("HTML", 3),
            ("CSS", 3),
        ]
    ),

    (
        "Frameworks and databases",
        [
            ("Flask", 1),
            ("SQLite", 1),
            ("Supabase", 1),
        ]
    ),

    (
        "Tools and technologies",
        [
            ("Git", 2),
            ("GitHub", 2),
            ("Kali Linux", 2),
            ("VMware", 2),
            ("MCP", 2),
        ]
    ),

    (
        "Security domains",
        [
            ("Cybersecurity", 2),
            ("Network Security", 1),
            ("Cryptography", 1),
            ("Ethical Hacking", 1),
            ("Privacy Engineering", 2),
        ]
    ),
]


PROJECTS = [
    {
        "slug": "cuproof-mcp-server",
        "title": "Privacy-Preserving Fingerprint Comparison",
        "kind": "Cybersecurity | Privacy Engineering",

        "summary": "Developed a Python-based MCP server exploring "
                   "privacy-preserving fingerprint comparison using "
                   "Cuproof range proofs and concepts from the BAZKP "
                   "biometric authentication scheme. The project "
                   "demonstrates how an AI agent can interact with "
                   "verification tools without directly exposing "
                   "sensitive biometric information.",

        "tech": [
            "Python",
            "MCP",
            "Cuproof Range Proofs",
            "BAZKP",
            "Privacy-Preserving Technologies",
        ],

        "challenges": [
            "Understanding and implementing range-proof concepts "
            "within a biometric privacy-preserving workflow.",
            "Integrating MCP tools and testing their interactions "
            "with an AI agent.",
        ],

        "outcomes": [
            "Developed a Python MCP server containing six tools.",
            "Performed manual and AI-agent-based testing.",
            "Created a proof-of-concept demonstration for "
            "privacy-preserving fingerprint comparison.",
        ],

        "limits": "Educational proof-of-concept. The fingerprint "
                  "comparison uses a simulated demonstration and "
                  "should not be considered a production biometric "
                  "authentication system.",

        "repo": "https://github.com/Diksha22-gg/mcp-server-demo",
        "demo": True,
    },

    {
        "slug": "arise-sentinel",
        "title": "ARISE & SENTINEL",
        "kind": "HER HACK 2K26 | Team Her Voice",

        "summary": "A women's safety technology concept developed "
                   "during HER HACK 2K26. ARISE focuses on voice-triggered "
                   "silent recording and access to legal assistance, "
                   "while SENTINEL is designed as a dashboard to help "
                   "identify potentially fraudulent SOS alerts.",

        "outcomes": [
            "Developed the ARISE and SENTINEL project concepts "
            "as part of Team Her Voice.",
        ],

        "limits": "",
        "repo": "",
        "demo": False,
    },
]


EXPERIENCE = [
    {
        "company": "ICU Medical India LLP",

        "role": "Privacy Engineering Intern",

        "period": "June 2026 – November 2026",

        "points": [
            "Worked on a privacy-preserving fingerprint comparison "
            "project exploring Cuproof range proofs and concepts "
            "from the BAZKP biometric authentication scheme.",

            "Developed a Python-based MCP server with six tools "
            "to demonstrate privacy-preserving verification "
            "and AI-agent interactions.",

            "Conducted manual and AI-agent-based testing, "
            "documented the implementation and developed "
            "a proof-of-concept demonstration.",
        ],
    },
]


RESEARCH = {
    "title": "Shadow AI in the Enterprise",

    "status": "Under Review",

    "author": "Sole Author",

    "summary": "A 12-page research paper titled "
               "'Shadow AI in Enterprise: A Cybersecurity Perspective "
               "on Risks, Impacts and Mitigation Strategies'. "
               "It examines the security implications of unauthorized "
               "AI adoption in enterprises, covering threat analysis, "
               "real-world case studies, regulatory frameworks "
               "and mitigation strategies.",

    "venue": "",
}


ACHIEVEMENTS = [
    (
        "Google Gemini Student Ambassador",
        "2026",
        "Selected as a Google Gemini Student Ambassador for 2026."
    ),

    (
        "HER HACK 2K26",
        "Hackathon",
        "Participated with Team Her Voice and worked on ARISE "
        "and SENTINEL, technology concepts focused on women's safety."
    ),

    (
        "Smart India Hackathon",
        "Participant",
        "Participated with a project concept focused on NATPAC."
    ),
]


COURSES = [
    ("Foundations of Cybersecurity", "Google, Coursera"),
    ("Play It Safe: Manage Security Risks", "Google, Coursera"),
    ("Cybersecurity Job Simulation", "Mastercard, Forage"),
    ("Cyber Job Simulation", "Deloitte Australia, Forage"),
]

