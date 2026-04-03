#!/usr/bin/env python3
"""
JobHunt Autopilot - Autonomous Job Application Agent
Winning Hackathon Demo: Full agent pipeline with reasoning + tools
"""

import json
from datetime import datetime
from agent.executor import JobHuntExecutor
from agent.memory import AgentMemory
from agent.tools import JobSearchTool, ResumeOptimizerTool, ApplicationTool

def demo_run():
    print("🚀 JOBHUNT AUTOPILOT - Hackathon Winning Demo")
    print("=" * 60)
    
    # Initialize agent components
    memory = AgentMemory()
    tools = {
        "job_search": JobSearchTool(),
        "resume_optimizer": ResumeOptimizerTool(),
        "apply_job": ApplicationTool()
    }
    
    executor = JobHuntExecutor(tools, memory)
    
    # LIVE DEMO INPUT (what judges see)
    user_input = """
    Find me Senior Python Engineer jobs in San Francisco 
    paying over $150k. I have 5+ years experience with 
    FastAPI, AWS, and ML models. Apply to top 5 matches.
    """
    
    print(f"\n🎯 USER INPUT: {user_input.strip()}")
    print("\n🤖 AGENT STARTING...")
    
    # Execute autonomously
    result = executor.run(user_input)
    
    print("\n🏆 FINAL RESULT:")
    print(json.dumps(result, indent=2))
    print("\n🎉 Demo Complete! Agent applied to jobs autonomously.")

if __name__ == "__main__":
    demo_run()