from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def home(request):

    projects = [

        {
            "title": "Employee Management System",
            "description": "A web-based employee management application built using Django and MySQL.",
            "technologies": [
                "Django",
                "Python",
                "MySQL",
                "HTML",
                "CSS",
                "JavaScript"
            ],
        },

        {
            "title": "Agentic AI Calling Automation",
            "description": "A dashboard designed to track campaign performance and improve reporting efficiency.",
            "technologies": [
                "AI",
                "Automation",
                "Dashboard",
                "Analytics"
            ],
        },

        {
            "title": "AI Healthcare Chatbot",
            "description": "An intent-based healthcare chatbot developed using Python, Machine Learning and NLP.",
            "technologies": [
                "Python",
                "Machine Learning",
                "NLP",
                "AI"
            ],
        },

        {
            "title": "Face Mask Detection",
            "description": "A real-time face mask detection system developed using Python and OpenCV.",
            "technologies": [
                "Python",
                "OpenCV",
                "Computer Vision",
                "Machine Learning"
            ],
        },

    ]


    skills = [
        "Python",
        "C",
        "Django",
        "JavaScript",
        "HTML",
        "CSS",
        "MySQL",
        "MongoDB",
        "Machine Learning",
        "NLP",
        "Power BI",
        "Advanced Excel",
        "GitHub",
        "Postman",
    ]


    context = {

        "projects": projects,

        "skills": skills,

    }


    return render(
        request,
        "home/index.html",
        context
    )