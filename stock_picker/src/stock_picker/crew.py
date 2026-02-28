from crewai import Crew, Process, Agent, Task
from crewai.project import CrewBase, agent, task, crew
from .models import StockList
from crewai_tools import SerperDevTool

tools = [SerperDevTool()]


@CrewBase
class StockCrew():

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def stock_generator(self):
        return Agent(
            config=self.agents_config['stock_generator'],
            tools=tools,
            memory=True
        )

    @agent
    def research_agent(self):
        return Agent(
            config=self.agents_config['research_agent'],
            tools=tools,
            memory=True
        )

    @agent
    def jhunjhunwala(self):
        return Agent(
            config=self.agents_config['jhunjhunwala']
        )

    @agent
    def damani(self):
        return Agent(
            config=self.agents_config['damani']
        )

    @agent
    def kedia(self):
        return Agent(
            config=self.agents_config['kedia']
        )

    @agent
    def porinju(self):
        return Agent(
            config=self.agents_config['porinju']
        )

    @agent
    def agrawal(self):
        return Agent(
            config=self.agents_config['agrawal']
        )

    @task
    def generate_stocks(self):
        return Task(
            config=self.tasks_config["generate_stocks"],
            output_pydantic=StockList
        )

    @task
    def research_stocks(self):
        return Task(
            config=self.tasks_config["research_stocks"]
        )

    @task
    def evaluate_stocks(self):
        return Task(
            config=self.tasks_config["evaluate_stocks"]
        )

    @crew
    def crew(self):

        manager = Agent(
            config=self.agents_config['manager']
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            manager_agent=manager,
            verbose=True
        )