# 🚀 JobHunt Autopilot - Hackathon Winning Agent

**Autonomous Job Application System** - Applies to jobs end-to-end without human intervention.

## 🏗️ Architecture Diagram
[User Input] → [Planner] → [Executor Loop] → [Final Output] ↓ [Memory] ←→ [Tools: Search/Resume/Apply]


## 🤖 Agent Workflow (5-Step Reasoning)

1. **PARSE**: Extract skills/location/salary from input
2. **SEARCH**: Query job APIs (mock LinkedIn/Indeed)  
3. **SCORE**: Semantic matching + ranking
4. **OPTIMIZE**: ATS-optimized resumes + cover letters
5. **APPLY**: Submit applications + track status

## 🎯 Live Demo Flow

```bash
python main.py
```