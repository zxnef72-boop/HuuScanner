def calculate_score(results):
    """
    results = {
        "headers": 2,
        "cookies": 1,
        "ssl": True,
        "robots": False,
        "security_txt": False,
        "waf": True,
        "forms": 3,
    }
    """

    score = 100

    
    score -= (6 - results.get("headers", 0)) * 5

    
    if results.get("cookies", 0) == 0:
        score -= 5

    
    if not results.get("ssl", False):
        score -= 20

    
    if not results.get("robots", False):
        score -= 2

    
    if not results.get("security_txt", False):
        score -= 2

    if score < 0:
        score = 0

    return score

def get_grade(score):

    if score >= 90:
        return "A+"

    elif score >= 80:
        return "A"

    elif score >= 70:
        return "B"

    elif score >= 60:
        return "C"

    elif score >= 50:
        return "D"

    return "F"