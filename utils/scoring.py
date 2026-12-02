
def calculate_match_score(candidate_skills, required_skills):

    candidate = {
        skill.strip().lower()
        for skill in candidate_skills
        if skill.strip()
    }

    required = {
        skill.strip().lower()
        for skill in required_skills
        if skill.strip()
    }

    matched_skills = candidate.intersection(required)

    missing_skills = required.difference(candidate)

    if not required:
        score = None

    else:
        score = round(
            (len(matched_skills) / len(required)) * 100,
            2
        )

    return {
        "match_score": score,
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "total_required_skills": len(required),
        "total_matched_skills": len(matched_skills)
    }
