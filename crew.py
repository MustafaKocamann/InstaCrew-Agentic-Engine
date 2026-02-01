from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from tools.search import SearchTools
import litellm
import time

litellm.num_retries = 5
litellm.retry_after = 15  # 15 saniye bekle


def task_callback(output):
    print("\n⏳ Rate limit için 60 saniye bekleniyor...\n")
    time.sleep(60)  # Her task sonrası 60 saniye bekle

groq_llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.7
)

@CrewBase
class InstagramCrew:
    """Instagram crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    @agent
    def market_researcher(self) -> Agent:
        return Agent(
            config = self.agents_config["market_researcher"],
            tools = [
                SearchTools.search_internet,
                SearchTools.search_instagram,
                SearchTools.open_page,
            ],
            verbose = True,
            llm = groq_llm,
            max_iter = 3,  
        )

    @agent
    def content_strategist(self) -> Agent:
        return Agent(
            config = self.agents_config["content_strategist"],
            verbose = True,
            llm = groq_llm,
        )

    @agent
    def visual_creator(self) -> Agent:
        return Agent(
            config = self.agents_config["visual_creator"],
            verbose = True,
            allow_delegation = False,
            llm = groq_llm,
        )

    @agent
    def copywriter(self) -> Agent:
        return Agent(
            config = self.agents_config["copywriter"],
            verbose = True,
            llm = groq_llm,
        )

    @task
    def market_research(self) -> Task:
        return Task(
            config = self.tasks_config["market_research"],
            agent = self.market_researcher(),
            output_file = "market_research.md",
        )

    @task
    def content_strategy_task(self) -> Task:
        return Task(
            config = self.tasks_config["content_strategy"],
            agent = self.content_strategist(),
        )

    @task
    def visual_content_task(self) -> Task:
        return Task(
            config = self.tasks_config["visual_content_creation"],
            agent = self.visual_creator(),
        )

    @task
    def copywriting_task(self) -> Task:
        return Task(
            config = self.tasks_config["copywriting"],
            agent = self.copywriter(),
        )

    @task
    def report_final_content(self) -> Task:
        return Task(
            config = self.tasks_config["report_final_content_strategy"],
            agent = self.content_strategist(),
            output_file = "final-content-strategy.md",
        )

    @crew 
    def crew(self) -> Crew:
        return Crew(
          agents = self.agents,
          tasks = self.tasks,
          process = Process.sequential,
          verbose = True,
          max_rpm = 10,
          cache = True,
          task_callback = task_callback,  # Her task sonrası bekle
        )