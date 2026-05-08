from agentkit import Agent
from tools import analyze_library_demand

agent = Agent(
    name="Library Book Demand Analyzer",
    model="gemma:2b",
    goal="Analyze library issue/return records to identify popular or underused books.",
    tools=[analyze_library_demand],
    max_steps=5,
)

agent.run("Use the analyze_library_demand tool to process ./input/library_data.csv and generate a fresh report at ./output/library_demand_report.md.")
