# Shopper's Crew Implementation for Meesho
# src/agenticshopping/crew.py

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List, Dict, Any
from .tools.meesho_tools import (
    ProductSearchTool,
    QualityAnalysisTool,
    OrderManagementTool,
    SellerAnalyticsTool,
    CustomerPreferenceTool
)

@CrewBase
class Agenticshopping():
    """Shopper's Crew - AI-Powered Multi-Agent Shopping Framework for Meesho"""

    agents: List[BaseAgent]
    tasks: List[Task]
    
    # Initialize tools
    def __init__(self):
        self.product_search_tool = ProductSearchTool()
        self.quality_analysis_tool = QualityAnalysisTool()
        self.order_management_tool = OrderManagementTool()
        self.seller_analytics_tool = SellerAnalyticsTool()
        self.customer_preference_tool = CustomerPreferenceTool()

    # ============================================================================
    # AGENT DEFINITIONS
    # ============================================================================
    
    @agent
    def discovery_agent(self) -> Agent:
        """Personal Shopping Assistant - Understands and finds products"""
        return Agent(
            config=self.agents_config['discovery_agent'],
            tools=[
                self.product_search_tool,
                self.customer_preference_tool
            ],
            verbose=True,
            max_iter=3,
            memory=True,
            allow_delegation=False
        )
    
    @agent
    def quality_analyst(self) -> Agent:
        """Product Quality Inspector - Ensures trust and authenticity"""
        return Agent(
            config=self.agents_config['quality_analyst'],
            tools=[
                self.quality_analysis_tool,
                self.product_search_tool
            ],
            verbose=True,
            max_iter=2,
            memory=True,
            allow_delegation=False
        )
    
    @agent
    def support_agent(self) -> Agent:
        """24/7 Customer Support Concierge"""
        return Agent(
            config=self.agents_config['support_agent'],
            tools=[
                self.order_management_tool
            ],
            verbose=True,
            max_iter=2,
            memory=True,
            allow_delegation=False
        )
    
    @agent
    def seller_copilot(self) -> Agent:
        """Seller Business Intelligence Partner"""
        return Agent(
            config=self.agents_config['seller_copilot'],
            tools=[
                self.seller_analytics_tool,
                self.product_search_tool
            ],
            verbose=True,
            max_iter=3,
            memory=True,
            allow_delegation=False
        )
    
    @agent
    def orchestrator(self) -> Agent:
        """Central Controller - Coordinates all agents"""
        return Agent(
            config=self.agents_config['orchestrator'],
            tools=[],  # Orchestrator primarily coordinates, doesn't need direct tools
            verbose=True,
            max_iter=1,
            memory=True,
            allow_delegation=True  # Can delegate to other agents
        )

    # ============================================================================
    # TASK DEFINITIONS
    # ============================================================================
    
    @task
    def product_discovery_task(self) -> Task:
        """Task for discovering and recommending products"""
        return Task(
            config=self.tasks_config['product_discovery_task'],
            agent=self.discovery_agent()
        )
    
    @task
    def quality_analysis_task(self) -> Task:
        """Task for analyzing product quality and trust"""
        return Task(
            config=self.tasks_config['quality_analysis_task'],
            agent=self.quality_analyst(),
            context=[self.product_discovery_task()]  # Depends on discovery results
        )
    
    @task
    def order_support_task(self) -> Task:
        """Task for handling order-related support"""
        return Task(
            config=self.tasks_config['order_support_task'],
            agent=self.support_agent()
        )
    
    @task
    def return_processing_task(self) -> Task:
        """Task for processing returns and refunds"""
        return Task(
            config=self.tasks_config['return_processing_task'],
            agent=self.support_agent()
        )
    
    @task
    def seller_analytics_task(self) -> Task:
        """Task for generating seller analytics and insights"""
        return Task(
            config=self.tasks_config['seller_analytics_task'],
            agent=self.seller_copilot()
        )
    
    @task
    def catalog_optimization_task(self) -> Task:
        """Task for optimizing product catalogs"""
        return Task(
            config=self.tasks_config['catalog_optimization_task'],
            agent=self.seller_copilot()
        )
    
    @task
    def shopping_journey_orchestration(self) -> Task:
        """Task for orchestrating complete shopping journey"""
        return Task(
            config=self.tasks_config['shopping_journey_orchestration'],
            agent=self.orchestrator(),
            context=[
                self.product_discovery_task(),
                self.quality_analysis_task()
            ],
            output_file='shopping_recommendations.md'
        )
    
    @task
    def platform_optimization_task(self) -> Task:
        """Task for platform-wide optimization"""
        return Task(
            config=self.tasks_config['platform_optimization_task'],
            agent=self.orchestrator(),
            output_file='platform_insights.md'
        )

    # ============================================================================
    # CREW CONFIGURATIONS
    # ============================================================================
    
    @crew
    def shopping_crew(self) -> Crew:
        """Crew for handling shopping journeys"""
        return Crew(
            agents=[
                self.discovery_agent(),
                self.quality_analyst(),
                self.orchestrator()
            ],
            tasks=[
                self.product_discovery_task(),
                self.quality_analysis_task(),
                self.shopping_journey_orchestration()
            ],
            process=Process.sequential,
            verbose=True,
            memory=True,
            cache=True,
            max_rpm=100,
            share_crew=True
        )
    
    @crew
    def support_crew(self) -> Crew:
        """Crew for handling customer support"""
        return Crew(
            agents=[
                self.support_agent()
            ],
            tasks=[
                self.order_support_task(),
                self.return_processing_task()
            ],
            process=Process.sequential,
            verbose=True,
            memory=True,
            cache=True
        )
    
    @crew
    def seller_crew(self) -> Crew:
        """Crew for seller operations"""
        return Crew(
            agents=[
                self.seller_copilot()
            ],
            tasks=[
                self.seller_analytics_task(),
                self.catalog_optimization_task()
            ],
            process=Process.sequential,
            verbose=True,
            memory=True,
            cache=True
        )
    
    @crew
    def crew(self) -> Crew:
        """Main crew that can handle all operations"""
        return Crew(
            agents=self.agents,  # All agents
            tasks=self.tasks,    # All tasks
            process=Process.sequential,
            verbose=True,
            memory=True,
            cache=True,
            max_rpm=100,
            share_crew=True
        )

    # ============================================================================
    # SPECIALIZED WORKFLOWS
    # ============================================================================
    
    def run_shopping_journey(self, query: str, customer_profile: Dict = None) -> str:
        """Execute a complete shopping journey"""
        inputs = {
            'query': query,
            'customer_profile': customer_profile or {},
            'product_id': None  # Will be filled by discovery agent
        }
        
        return self.shopping_crew().kickoff(inputs=inputs)
    
    def run_customer_support(self, order_id: str, issue: str) -> str:
        """Handle customer support request"""
        inputs = {
            'order_id': order_id,
            'issue': issue,
            'reason': issue  # For return processing
        }
        
        return self.support_crew().kickoff(inputs=inputs)
    
    def run_seller_optimization(self, seller_id: str, category: str = None) -> str:
        """Optimize seller operations"""
        inputs = {
            'seller_id': seller_id,
            'category': category or 'all'
        }
        
        return self.seller_crew().kickoff(inputs=inputs)
    
    def run_platform_optimization(self) -> str:
        """Analyze and optimize platform operations"""
        inputs = {
            'analysis_period': 'last_30_days',
            'focus_areas': ['customer_satisfaction', 'seller_performance', 'logistics']
        }
        
        platform_crew = Crew(
            agents=[self.orchestrator()],
            tasks=[self.platform_optimization_task()],
            process=Process.sequential,
            verbose=True
        )
        
        return platform_crew.kickoff(inputs=inputs)