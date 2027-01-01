import re


def analyse_project(project_text):

    text = project_text.strip()
    text_lower = text.lower()

    # 1. Validate project description
    project_keywords = [
        "website", "app", "application", "system",
        "software", "platform", "project", "develop",
        "create", "build", "design", "need", "require",
        "want"
    ]

    if not any(word in text_lower for word in project_keywords):
        return {
            "error": "This doesn't appear to be a project description. Please enter a valid project request."
        }

    # 2. Define project requirements and alternative word forms
    requirement_patterns = {

        "website": [
            r"\bwebsite\b",
            r"\bweb site\b"
        ],

        "mobile app": [
            r"\bmobile app\b",
            r"\bmobile application\b"
        ],

        "android app": [
            r"\bandroid app\b",
            r"\bandroid application\b"
        ],

        "ios app": [
            r"\bios app\b",
            r"\bios application\b"
        ],

        "online ordering": [
            r"\bonline ordering\b",
            r"\border online\b"
        ],

        "contact page": [
            r"\bcontact page\b",
            r"\bcontact us page\b"
        ],

        "registration": [
            r"\bregister\b",
            r"\bregistration\b",
            r"\bsign up\b",
            r"\bsignup\b"
        ],

        "login": [
            r"\blogin\b",
            r"\blog in\b",
            r"\bsign in\b",
            r"\bsignin\b"
        ],

        "payment": [
            r"\bpayment\b",
            r"\bpayments\b",
            r"\bpay online\b",
            r"\bonline payment\b",
            r"\bonline payments\b"
        ],

        "dashboard": [
            r"\bdashboard\b"
        ],

        "booking": [
            r"\bbooking\b",
            r"\bbook\b",
            r"\breservation\b"
        ],

        "search": [
            r"\bsearch\b",
            r"\bsearching\b"
        ],

        "shopping cart": [
            r"\bshopping cart\b",
            r"\bcart\b"
        ],

        "admin panel": [
            r"\badmin panel\b",
            r"\badministrator panel\b"
        ],

        "food delivery": [
            r"\bfood delivery\b",
            r"\bdeliver food\b"
        ],

        "order tracking": [
            r"\border tracking\b",
            r"\btrack orders\b",
            r"\btrack order\b"
        ],

        "menu": [
            r"\bmenu\b"
        ],

        "user profile": [
            r"\buser profile\b",
            r"\bprofile management\b"
        ],

        "notifications": [
            r"\bnotification\b",
            r"\bnotifications\b"
        ],

        "reviews": [
            r"\breview\b",
            r"\breviews\b",
            r"\bratings\b"
        ],

        "product catalogue": [
            r"\bproduct catalogue\b",
            r"\bproduct catalog\b"
        ],

        "checkout": [
            r"\bcheckout\b"
        ],

        "database": [
            r"\bdatabase\b"
        ],

        "chat support": [
            r"\bchat support\b",
            r"\blive chat\b"
        ],

        "location tracking": [
            r"\blocation tracking\b",
            r"\btrack location\b"
        ],

        "inventory": [
            r"\binventory\b",
            r"\bstock management\b"
        ],

        "appointment": [
            r"\bappointment\b",
            r"\bappointments\b"
        ],

        "report generation": [
            r"\breport generation\b",
            r"\bgenerate reports\b"
        ],

        "authentication": [
            r"\bauthentication\b",
            r"\bauthenticate\b"
        ],

        # Educational project requirements
        "attendance management": [
            r"\battendance\b",
            r"\battendance management\b"
        ],

        "examination results": [
            r"\bexamination results\b",
            r"\bexam results\b",
            r"\bresults\b"
        ],

        "study material downloads": [
            r"\bstudy materials\b",
            r"\bstudy material\b",
            r"\bdownload notes\b"
        ],

        "notes upload": [
            r"\bupload notes\b",
            r"\bupload study materials\b",
            r"\bupload materials\b"
        ]
    }

    # 3. Vague words
    vague_words = [
        "modern", "simple", "attractive", "beautiful",
        "user-friendly", "easy", "fast",
        "as soon as possible", "asap", "soon",
        "affordable", "professional"
    ]

    sentences = re.split(r'(?<=[.!?])\s+', text)

    confirmed = []
    unclear = []

    # 4. Identify confirmed requirements with evidence
    for requirement, patterns in requirement_patterns.items():

        for pattern in patterns:

            match = re.search(pattern, text_lower)

            if match:

                evidence = next(
                    (
                        sentence for sentence in sentences
                        if re.search(pattern, sentence, re.IGNORECASE)
                    ),
                    match.group()
                )

                confirmed.append({
                    "requirement": requirement,
                    "evidence": evidence
                })

                # Stop after first match to avoid duplicates
                break

    # 5. Identify unclear requirements
    for word in vague_words:

        pattern = r'\b' + re.escape(word) + r'\b'

        if re.search(pattern, text_lower):

            evidence = next(
                (
                    sentence for sentence in sentences
                    if re.search(pattern, sentence, re.IGNORECASE)
                ),
                word
            )

            unclear.append({
                "requirement": word,
                "evidence": evidence,
                "reason": f"The term '{word}' needs further clarification."
            })

    # 6. Extract target audience
    audience_patterns = {
        "Students": [
            r"\bstudents?\b"
        ],

        "Faculty": [
            r"\bfaculty\b",
            r"\bteachers?\b",
            r"\blecturers?\b",
            r"\bprofessors?\b"
        ],

        "Customers": [
            r"\bcustomers?\b",
            r"\bbuyers?\b"
        ],

        "Administrators": [
            r"\badmins?\b",
            r"\badministrators?\b"
        ],

        "Employees": [
            r"\bemployees?\b",
            r"\bstaff\b"
        ],

        "Patients": [
            r"\bpatients?\b"
        ]
    }

    target_audience = []

    for audience, patterns in audience_patterns.items():

        if any(
            re.search(pattern, text_lower)
            for pattern in patterns
        ):

            target_audience.append(audience)

    # 7. Extract budget
    budget_match = re.search(
        r'(?:Rs\.?|INR|₹)\s*[\d,]+(?:\.\d{1,2})?',
        text,
        re.IGNORECASE
    )

    budget = (
        budget_match.group()
        if budget_match
        else "To be confirmed"
    )

    # 8. Extract deadline
    deadline_match = re.search(
        r'\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b',
        text,
        re.IGNORECASE
    )

    deadline = (
        deadline_match.group()
        if deadline_match
        else "To be confirmed"
    )

    # 9. Identify missing information
    missing = []

    if budget == "To be confirmed":
        missing.append({
            "category": "Budget",
            "message": "Budget details have not been provided."
        })

    if deadline == "To be confirmed":
        missing.append({
            "category": "Deadline",
            "message": "Deadline details have not been provided."
        })

    if not target_audience:
        missing.append({
            "category": "Target Audience",
            "message": "Target audience details have not been provided."
        })

    missing_categories = {

        "Design Preferences": [
    "colour", "colours",
    "color", "colors",
    "theme", "themes",
    "layout",
    "reference website", "reference design"
],

        "Maintenance": [
            "maintenance", "technical support", "updates"
        ]
    }

    for category, keywords in missing_categories.items():

        if not any(
            re.search(r'\b' + re.escape(keyword) + r'\b', text_lower)
            for keyword in keywords
        ):

            missing.append({
                "category": category,
                "message": category + " details have not been provided."
            })

    # 10. Generate clarification questions
    question_templates = {

        "Budget": "What is the estimated budget allocated for this project?",

        "Deadline": "What is your preferred project completion date?",

        "Target Audience": "Who will be the primary users of this application or website?",

        "Design Preferences": "Do you have any preferred colours, themes, or reference websites?",

        "Maintenance": "Would you require ongoing maintenance, technical support, or future updates?"
    }

    clarification_questions = []

    for item in missing:

        category = item["category"]

        if category in question_templates:

            clarification_questions.append(
                question_templates[category]
            )

    # Questions for vague requirements
    for item in unclear:

        word = item["requirement"]

        clarification_questions.append(
            f"What exactly do you mean by '{word}'?"
        )

    # 11. Generate structured project brief
    missing_categories_list = [
        item["category"] for item in missing
    ]

    project_brief = {

        "Project Overview": text,

        "Required Features": [
            item["requirement"] for item in confirmed
        ],

        "Unclear Requirements": [
            item["requirement"] for item in unclear
        ],

        "Target Audience": (
            ", ".join(target_audience)
            if target_audience
            else "To be confirmed"
        ),

        "Budget": budget,

        "Deadline": deadline,

        "Design Preferences": (
            "To be confirmed"
            if "Design Preferences" in missing_categories_list
            else "Provided by client"
        ),

        "Maintenance": (
            "To be confirmed"
            if "Maintenance" in missing_categories_list
            else "Provided by client"
        ),

        "Pending Information": missing_categories_list,

        "Project Status": (
            "Needs Client Clarification"
            if missing or unclear
            else "Ready to Proceed"
        )
    }

    # 12. Return analysis results
    return {

        "confirmed": confirmed,

        "unclear": unclear,

        "missing": missing,

        "clarification_questions": clarification_questions,

        "project_brief": project_brief
    }