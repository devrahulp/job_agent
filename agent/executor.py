from agent.planner import JobHuntPlanner

class JobHuntExecutor:
    """Main agent loop: observe → think → act → repeat"""
    
    MAX_STEPS = 20
    
    def __init__(self, tools, memory):
        self.tools = tools
        self.memory = memory
        self.planner = JobHuntPlanner()
    
    def run(self, user_input):
        """Complete autonomous execution"""
        self.memory.set("start_time", str(datetime.now()))
        self.memory.set("user_input", user_input)
        
        step = 0
        while step < self.MAX_STEPS:
            # OBSERVE: Current memory state
            observation = self.memory.get_all()
            
            # THINK: Plan next action
            action = self.planner.plan_next_action(self.memory, step)
            
            print(f"\n🧠 Step {step+1}: {action.upper()}")
            
            # ACT: Execute tool
            result = self._execute_action(action, observation)
            
            # Update memory
            self.memory.set(f"step_{step}", {
                "action": action,
                "result": result,
                "timestamp": str(datetime.now())
            })
            
            step += 1
            
            # Check if complete
            if self._is_complete(result):
                break
        
        return self._generate_final_output()
    
    def _execute_action(self, action, observation):
        """Route to correct tool"""
        tool_map = {
            "parse_user_profile": self._parse_profile,
            "search_jobs": lambda obs: self.tools["job_search"].search(obs),
            "score_job_matches": self._score_jobs,
            "optimize_resume": lambda obs: self.tools["resume_optimizer"].optimize(obs),
            "generate_cover_letters": self._generate_covers,
            "apply_jobs": lambda obs: self.tools["apply_job"].submit(obs),
            "track_applications": self._track_status
        }
        
        return tool_map.get(action, lambda x: {"error": "Unknown action"})(observation)
    
    def _is_complete(self, result):
        return result.get("status") == "complete"
    
    def _generate_final_output(self):
        applications = self.memory.get("applications", [])
        return {
            "status": "success",
            "applications_submitted": len(applications),
            "top_jobs": applications[:3],
            "success_rate": f"{len([a for a in applications if a.get('status') == 'sent'])/len(applications)*100:.1f}%",
            "execution_steps": self.memory.get_all()
        }
    
    # Helper methods (simplified for demo)
    def _parse_profile(self, obs):
        return {"profile": {"skills": ["FastAPI", "AWS", "ML"], "experience": 5, "location": "SF", "salary": 150000}}
    
    def _score_jobs(self, obs):
        jobs = obs.get("jobs", [])
        scored = [{"job": j, "score": 85 + i*5} for i, j in enumerate(jobs[:5])]
        self.memory.set("scored_jobs", scored)
        return {"scored_jobs": scored}
    
    def _generate_covers(self, obs):
        return {"cover_letters": ["Personalized letter 1", "Personalized letter 2"]}
    
    def _track_status(self, obs):
        return {"status": "complete", "tracking_link": "dashboard.jobhunt.ai"}