import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task







@CrewBase
class UjimaSaccoAgentPrideSystemCrew:
    """UjimaSaccoAgentPrideSystem crew"""

    
    @agent
    def scout_agent___financial_literacy_coach(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["scout_agent___financial_literacy_coach"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.0-flash-lite",
                
                
            ),
            
        )
        
    
    @agent
    def guardian_agent___loan_triage_officer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["guardian_agent___loan_triage_officer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.0-flash-lite",
                
                
            ),
            
        )
        
    
    @agent
    def hunter_agent___human_in_loop_coordinator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["hunter_agent___human_in_loop_coordinator"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.0-flash-lite",
                
                
            ),
            
        )
        
    

    
    @task
    def analyze_member_financial_context(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_member_financial_context"],
            markdown=False,
            
            
        )
    
    @task
    def conduct_loan_assessment_and_scoring(self) -> Task:
        return Task(
            config=self.tasks_config["conduct_loan_assessment_and_scoring"],
            markdown=False,
            
            
        )
    
    @task
    def prepare_officer_briefing_packet(self) -> Task:
        return Task(
            config=self.tasks_config["prepare_officer_briefing_packet"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the UjimaSaccoAgentPrideSystem crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="gemini/gemini-2.0-flash-lite"),
        )


