def optimize_resume(job_description):
    """Generate ATS-optimized resume section"""
    keywords = job_description.split()[:10]  # Extract key skills
    return f"Optimized resume with keywords: {' '.join(keywords)}"