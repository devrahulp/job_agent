def match_jobs_to_profile(jobs, profile):
    """Semantic job matching (use embeddings in production)"""
    scores = []
    for job in jobs:
        score = min(100, 70 + len(set(profile["skills"]) & set(job["description"].split())))
        scores.append({"job": job, "score": score})
    return sorted(scores, key=lambda x: x["score"], reverse=True)