class JobHuntPlanner:
    """Multi-step reasoning: Breaks complex job search into actions"""
    
    def __init__(self):
        self.steps = [
            "parse_user_profile",
            "search_jobs", 
            "score_job_matches",
            "optimize_resume",
            "generate_cover_letters",
            "apply_jobs",
            "track_applications"
        ]
    
    def plan_next_action(self, memory, current_step):
        """Decide what to do next based on memory/state"""
        state = memory.get("state")
        
        if state.get("profile") is None:
            return "parse_user_profile"
        
        if state.get("jobs") is None:
            return "search_jobs"
            
        if len(state.get("scored_jobs", [])) == 0:
            return "score_job_matches"
            
        if state.get("optimized_resumes") is None:
            return "optimize_resume"
            
        if state.get("applications") is None:
            return "apply_jobs"
            
        return "track_applications"
    
    def create_plan(self, user_input):
        """Generate initial plan"""
        return {
            "goal": "Apply to top job matches autonomously",
            "steps": self.steps,
            "user_input": user_input
        }