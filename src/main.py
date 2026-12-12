"""A small, provider-independent supervisor/worker orchestration example."""
import argparse
from dataclasses import dataclass
from typing import Callable

@dataclass
class Agent:
    name: str
    run: Callable[[str], str]

def research(task):
    return f"Research plan for: {task}\n- Define the question and scope\n- Identify authoritative sources\n- Record evidence, dates and uncertainty"

def analyze(task):
    return f"Analysis framework for: {task}\n- Compare supporting and opposing evidence\n- Identify assumptions and risks\n- Note missing information"

def write(task):
    return f"Draft structure for: {task}\n1. Executive summary\n2. Evidence and analysis\n3. Risks and limitations\n4. Conclusion and next steps"

class Supervisor:
    def __init__(self, agents):
        self.agents = agents
    def run(self, task):
        if not task.strip(): raise ValueError("Task cannot be empty.")
        outputs=[]
        for agent in self.agents:
            result=agent.run(task)
            outputs.append((agent.name,result))
        return outputs

def main():
    p=argparse.ArgumentParser(); p.add_argument("--task",required=True); a=p.parse_args()
    agents=[Agent("Researcher",research),Agent("Analyst",analyze),Agent("Writer",write)]
    print("SUPERVISOR PLAN: delegate research, analysis and drafting.\n")
    for name,result in Supervisor(agents).run(a.task):
        print(f"=== {name} ===\n{result}\n")
    print("Human review required before relying on or publishing the output.")
if __name__=="__main__": main()
