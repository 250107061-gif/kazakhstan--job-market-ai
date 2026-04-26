import json

DEMO_DATA = [
    {"title": "Python Developer", "company": "Kolesa Group", "city": "Almaty", "salary_min": 400000, "salary_max": 700000, "skills": "Python, Django, PostgreSQL, Docker", "category": "IT"},
    {"title": "Data Scientist", "company": "Kaspi Bank", "city": "Almaty", "salary_min": 500000, "salary_max": 900000, "skills": "Python, ML, TensorFlow, SQL", "category": "IT"},
    {"title": "Frontend Developer", "company": "Chocofamily", "city": "Almaty", "salary_min": 350000, "salary_max": 600000, "skills": "React, JavaScript, TypeScript, CSS", "category": "IT"},
    {"title": "DevOps Engineer", "company": "Jusan Bank", "city": "Astana", "salary_min": 500000, "salary_max": 800000, "skills": "Kubernetes, Docker, CI/CD, AWS", "category": "IT"},
    {"title": "Product Manager", "company": "OLX Kazakhstan", "city": "Almaty", "salary_min": 450000, "salary_max": 750000, "skills": "Agile, Jira, Analytics, SQL", "category": "Management"},
    {"title": "Java Developer", "company": "Halyk Bank", "city": "Almaty", "salary_min": 420000, "salary_max": 680000, "skills": "Java, Spring Boot, Microservices, SQL", "category": "IT"},
    {"title": "UX/UI Designer", "company": "Air Astana", "city": "Almaty", "salary_min": 280000, "salary_max": 480000, "skills": "Figma, Adobe XD, Prototyping, UX Research", "category": "Design"},
    {"title": "Data Analyst", "company": "Freedom Finance", "city": "Astana", "salary_min": 350000, "salary_max": 550000, "skills": "SQL, Excel, Tableau, Python", "category": "Analytics"},
    {"title": "Mobile Developer (iOS)", "company": "Forte Bank", "city": "Almaty", "salary_min": 400000, "salary_max": 700000, "skills": "Swift, Xcode, iOS SDK, REST API", "category": "IT"},
    {"title": "QA Engineer", "company": "Beeline Kazakhstan", "city": "Almaty", "salary_min": 250000, "salary_max": 400000, "skills": "Selenium, Python, Postman, JIRA", "category": "IT"},
    {"title": "Business Analyst", "company": "KPMG Kazakhstan", "city": "Almaty", "salary_min": 380000, "salary_max": 620000, "skills": "SQL, Excel, Power BI, Visio", "category": "Analytics"},
    {"title": "ML Engineer", "company": "Narxoz University", "city": "Almaty", "salary_min": 450000, "salary_max": 800000, "skills": "Python, PyTorch, MLOps, Docker", "category": "IT"},
    {"title": "Marketing Manager", "company": "Magnum Cash & Carry", "city": "Almaty", "salary_min": 200000, "salary_max": 380000, "skills": "SMM, Google Ads, Analytics, Excel", "category": "Marketing"},
    {"title": "Fullstack Developer", "company": "Arbuz.kz", "city": "Almaty", "salary_min": 380000, "salary_max": 650000, "skills": "Node.js, React, MongoDB, AWS", "category": "IT"},
    {"title": "Cybersecurity Analyst", "company": "KazMunayGas", "city": "Astana", "salary_min": 500000, "salary_max": 850000, "skills": "Security, Linux, Python, Networking", "category": "IT"},
    {"title": "System Administrator", "company": "Kcell", "city": "Almaty", "salary_min": 220000, "salary_max": 350000, "skills": "Linux, Windows Server, VMware, Networking", "category": "IT"},
    {"title": "Cloud Architect", "company": "Technodom", "city": "Almaty", "salary_min": 600000, "salary_max": 1000000, "skills": "AWS, Azure, Kubernetes, Terraform", "category": "IT"},
    {"title": "Financial Analyst", "company": "Bank CenterCredit", "city": "Almaty", "salary_min": 300000, "salary_max": 500000, "skills": "Excel, SQL, 1C, Bloomberg", "category": "Finance"},
    {"title": "HR Manager", "company": "ERG", "city": "Astana", "salary_min": 250000, "salary_max": 420000, "skills": "HR, Recruiting, 1C, Excel", "category": "HR"},
    {"title": "Project Manager", "company": "Samruk-Kazyna", "city": "Astana", "salary_min": 420000, "salary_max": 700000, "skills": "PMP, Agile, MS Project, Excel", "category": "Management"},
]


def analyze_data(data):
    categories = {}
    for job in data:
        cat = job["category"]
        categories[cat] = categories.get(cat, 0) + 1

    avg_salary = {}
    salary_count = {}
    for job in data:
        cat = job["category"]
        avg = (job["salary_min"] + job["salary_max"]) / 2
        avg_salary[cat] = avg_salary.get(cat, 0) + avg
        salary_count[cat] = salary_count.get(cat, 0) + 1

    for cat in avg_salary:
        avg_salary[cat] = int(avg_salary[cat] / salary_count[cat])

    all_skills = {}
    for job in data:
        for skill in job["skills"].split(", "):
            all_skills[skill.strip()] = all_skills.get(skill.strip(), 0) + 1

    top_skills = sorted(all_skills.items(), key=lambda x: x[1], reverse=True)[:10]

    cities = {}
    for job in data:
        cities[job["city"]] = cities.get(job["city"], 0) + 1

    it_count = categories.get("IT", 0)

    return {
        "total_vacancies": len(data),
        "categories": categories,
        "avg_salary_by_category": avg_salary,
        "top_skills": top_skills,
        "cities": cities,
        "it_percentage": round(it_count / len(data) * 100, 1),
        "highest_salary_category": max(avg_salary, key=avg_salary.get),
        "highest_salary_value": max(avg_salary.values()),
    }


def claude_analysis(results):
    prompt = f"""
    You are a labor market analyst for Kazakhstan.
    Analyze the following job market data and provide 3 key insights for students.

    Data:
    - Total vacancies: {results['total_vacancies']}
    - IT share: {results['it_percentage']}%
    - Categories: {results['categories']}
    - Average salary by category: {results['avg_salary_by_category']}
    - Top 5 skills: {results['top_skills'][:5]}

    Format: 3 numbered insights, each 2-3 sentences.
    """

    insights = """
    Claude API Insights (Demo Mode):

    1. IT Sector Dominance: 60% of all vacancies belong to the IT sector,
       reflecting Kazakhstan's rapid digital transformation across banking and tech.

    2. Python is the #1 Universal Skill: Python appears across IT, analytics,
       and finance roles — making it the single most valuable skill to learn.

    3. Cloud Skills = Highest Salary: Cloud/DevOps engineers earn up to 1,000,000 KZT/month,
       which is 2x the market average. AWS and Kubernetes are the top certifications to pursue.
    """

    return insights


def main():
    print("=" * 60)
    print("KAZAKHSTAN JOB MARKET ANALYSIS")
    print("=" * 60)

    results = analyze_data(DEMO_DATA)

    print(f"\nTotal vacancies: {results['total_vacancies']}")
    print(f"IT share: {results['it_percentage']}%")

    print(f"\nVacancies by category:")
    for cat, count in sorted(results['categories'].items(), key=lambda x: x[1], reverse=True):
        print(f"   {cat}: {count} vacancies")

    print(f"\nAverage salary (KZT):")
    for cat, sal in sorted(results['avg_salary_by_category'].items(), key=lambda x: x[1], reverse=True):
        bar = "█" * (sal // 100000)
        print(f"   {cat:15} {sal:,} KZT  {bar}")

    print(f"\nTop 10 Skills:")
    for i, (skill, count) in enumerate(results['top_skills'], 1):
        print(f"   {i:2}. {skill} ({count} vacancies)")

    print(f"\nBy City:")
    for city, count in sorted(results['cities'].items(), key=lambda x: x[1], reverse=True):
        print(f"   {city}: {count} vacancies")

    print("\n" + "=" * 60)
    print(claude_analysis(results))

    with open("results.json", "w", encoding="utf-8") as f:
        json.dump({**results, "top_skills": results["top_skills"]}, f, ensure_ascii=False, indent=2)

    print("Saved to results.json")


if __name__ == "__main__":
    main()
