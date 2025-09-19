#!/usr/bin/env python
# src/agenticshopping/main.py
# Main execution file for Shopper's Crew - Meesho AI Agent Framework

import sys
import warnings
from datetime import datetime
from typing import Dict, Any
import os
import json

if "CHROMA_OPENAI_API_KEY" not in os.environ:
    if "OPENAI_API_KEY" in os.environ:
        os.environ["CHROMA_OPENAI_API_KEY"] = os.environ["OPENAI_API_KEY"]

from aishopping.crew import Agenticshopping

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

from dotenv import load_dotenv
load_dotenv()


def run():
    """
    Run the crew - Main entry point for different workflows
    """
    print("\n" + "="*60)
    print("🛍️ SHOPPER'S CREW - Meesho AI Agent Framework")
    print("="*60)
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        workflow = sys.argv[1].lower()
    else:
        workflow = "demo"
    
    crew = Agenticshopping()
    
    if workflow == "shopping":
        run_shopping_journey(crew)
    elif workflow == "support":
        run_customer_support(crew)
    elif workflow == "seller":
        run_seller_analytics(crew)
    elif workflow == "platform":
        run_platform_optimization(crew)
    elif workflow == "demo":
        run_demo(crew)
    else:
        run_interactive(crew)

def run_shopping_journey(crew: Agenticshopping):
    """Execute shopping journey workflow"""
    print("\n🛒 SHOPPING JOURNEY WORKFLOW")
    print("-" * 40)
    
    # Get user input
    query = input("Enter your shopping query (or press Enter for demo): ").strip()
    if not query:
        query = "Show me cotton sarees for summer wedding under 2000 rupees"
    
    # Prepare base inputs
    inputs = {
        'query': query,
        'customer_profile': {
            'name': 'Arghadeep Biswas',
            'location': 'Kharagpur',
            'preferences': 'Oversized Theme based Tshirts'
        },
        'current_year': str(datetime.now().year)
    }

    try:
        print(f"\n🔍 Searching for: {query}")
        print("⏳ AI agents are working on your request...\n")

        # ✅ Step 1: Use ProductSearchTool to get candidate products
        search_tool = crew.product_search_tool
        search_results_json = search_tool._run(query=query, max_price=800)  # example filter
        search_results = json.loads(search_results_json)

        if search_results["total_results"] > 0:
            first_product = search_results["products"][0]
            inputs["product_id"] = first_product["id"]
            print(f"🎯 Selected Product ID: {first_product['id']} ({first_product['name']})")
        else:
            # fallback if nothing found
            inputs["product_id"] = "MEEP001"
            print("⚠️ No matching products found, using fallback product_id")

        # ✅ Step 2: Kick off the crew with enriched inputs
        result = crew.shopping_crew().kickoff(inputs=inputs)
        
        print("\n✅ SHOPPING RECOMMENDATIONS READY!")
        print("-" * 40)
        print(result)
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

def run_customer_support(crew: Agenticshopping):
    """Execute customer support workflow"""
    print("\n🎧 CUSTOMER SUPPORT WORKFLOW")
    print("-" * 40)
    
    order_id = input("Enter Order ID (or press Enter for demo): ").strip()
    if not order_id:
        order_id = "MEE2024XXX"
    
    issue = input("Describe the issue (or press Enter for demo): ").strip()
    if not issue:
        issue = "Product color is different from what was shown in the image"
    
    inputs = {
        'order_id': order_id,
        'issue': issue,
        'reason': issue,
        'current_year': str(datetime.now().year)
    }
    
    try:
        print(f"\n📦 Processing support request for Order: {order_id}")
        print(f"🔍 Issue: {issue}")
        print("⏳ Support agent is analyzing your request...\n")
        
        result = crew.support_crew().kickoff(inputs=inputs)
        
        print("\n✅ SUPPORT RESOLUTION READY!")
        print("-" * 40)
        print(result)
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

def run_seller_analytics(crew: Agenticshopping):
    """Execute seller analytics workflow"""
    print("\n📊 SELLER ANALYTICS WORKFLOW")
    print("-" * 40)
    
    seller_id = input("Enter Seller ID (or press Enter for demo): ").strip()
    if not seller_id:
        seller_id = "SELLER123"
    
    category = input("Enter product category (or press Enter for all): ").strip()
    if not category:
        category = "all"
    
    inputs = {
        'seller_id': seller_id,
        'category': category,
        'current_year': str(datetime.now().year)
    }
    
    try:
        print(f"\n📈 Generating analytics for Seller: {seller_id}")
        print(f"📦 Category: {category}")
        print("⏳ AI is analyzing your business metrics...\n")
        
        result = crew.seller_crew().kickoff(inputs=inputs)
        
        print("\n✅ SELLER ANALYTICS READY!")
        print("-" * 40)
        print(result)
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

def run_platform_optimization(crew: Agenticshopping):
    """Execute platform optimization workflow"""
    print("\n🚀 PLATFORM OPTIMIZATION WORKFLOW")
    print("-" * 40)
    
    inputs = {
        'analysis_period': 'last_30_days',
        'focus_areas': ['customer_satisfaction', 'seller_performance', 'logistics'],
        'current_year': str(datetime.now().year)
    }
    
    try:
        print("🔍 Analyzing platform-wide operations...")
        print("📊 Focus areas: Customer Satisfaction, Seller Performance, Logistics")
        print("⏳ Generating comprehensive insights...\n")
        
        # Use the main crew for platform optimization
        result = crew.crew().kickoff(inputs=inputs)
        
        print("\n✅ PLATFORM INSIGHTS READY!")
        print("-" * 40)
        print(result)
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

def run_demo(crew: Agenticshopping):
    """Run a comprehensive demo of all capabilities"""
    print("\n🎯 COMPREHENSIVE DEMO MODE")
    print("-" * 40)
    print("Running through all agent capabilities...\n")
    
    # Demo 1: Shopping Journey
    print("\n" + "="*50)
    print("DEMO 1: AI-Powered Product Discovery")
    print("="*50)
    
    shopping_inputs = {
        'query': 'Show me silk sarees for Diwali under 3000',
        'customer_profile': {
            'name': 'Demo User',
            'preferences': 'Traditional, Premium quality'
        },
        'product_id': 'MEEP001',
        'current_year': str(datetime.now().year)
    }
    
    try:
        result = crew.shopping_crew().kickoff(inputs=shopping_inputs)
        print(result[:500] + "...\n")  # Show partial result
    except Exception as e:
        print(f"Demo 1 Error: {e}\n")
    
    # Demo 2: Customer Support
    print("\n" + "="*50)
    print("DEMO 2: Intelligent Customer Support")
    print("="*50)
    
    support_inputs = {
        'order_id': 'DEMO2024001',
        'issue': 'Received wrong size',
        'reason': 'Size mismatch - received L instead of M',
        'current_year': str(datetime.now().year)
    }
    
    try:
        result = crew.support_crew().kickoff(inputs=support_inputs)
        print(result[:500] + "...\n")  # Show partial result
    except Exception as e:
        print(f"Demo 2 Error: {e}\n")
    
    print("\n✅ Demo completed! Use specific workflows for detailed results.")

def run_interactive(crew: Agenticshopping):
    """Run interactive mode with menu"""
    while True:
        print("\n" + "="*60)
        print("🛍️ SHOPPER'S CREW - Interactive Mode")
        print("="*60)
        print("\n📋 Choose an option:")
        print("1. 🛒 Shopping Journey (Find products)")
        print("2. 🎧 Customer Support (Track/Return orders)")
        print("3. 📊 Seller Analytics (Business insights)")
        print("4. 🚀 Platform Optimization (System analysis)")
        print("5. 🎯 Run Complete Demo")
        print("6. 🚪 Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            run_shopping_journey(crew)
        elif choice == "2":
            run_customer_support(crew)
        elif choice == "3":
            run_seller_analytics(crew)
        elif choice == "4":
            run_platform_optimization(crew)
        elif choice == "5":
            run_demo(crew)
        elif choice == "6":
            print("\n👋 Thank you for using Shopper's Crew! Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

def train():
    """
    Train the crew for a given number of iterations
    """
    print("\n🎓 TRAINING MODE")
    print("-" * 40)
    
    inputs = {
        "query": "Find best products for Indian festivals",
        "order_id": "TRAIN001",
        "issue": "Training scenario",
        "seller_id": "SELLER_TRAIN",
        "current_year": str(datetime.now().year)
    }
    
    try:
        crew = Agenticshopping()
        n_iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 3
        filename = sys.argv[2] if len(sys.argv) > 2 else "training_data.pkl"
        
        print(f"Training for {n_iterations} iterations...")
        crew.crew().train(n_iterations=n_iterations, filename=filename, inputs=inputs)
        print("✅ Training completed!")
        
    except Exception as e:
        raise Exception(f"An error occurred while training: {e}")

def replay():
    """
    Replay the crew execution from a specific task
    """
    print("\n🔄 REPLAY MODE")
    print("-" * 40)
    
    try:
        crew = Agenticshopping()
        task_id = sys.argv[1] if len(sys.argv) > 1 else "task_001"
        
        print(f"Replaying from task: {task_id}")
        crew.crew().replay(task_id=task_id)
        print("✅ Replay completed!")
        
    except Exception as e:
        raise Exception(f"An error occurred while replaying: {e}")

def test():
    """
    Test the crew execution and return results
    """
    print("\n🧪 TEST MODE")
    print("-" * 40)
    
    inputs = {
        "query": "Test product search",
        "order_id": "TEST001",
        "issue": "Test issue",
        "seller_id": "SELLER_TEST",
        "current_year": str(datetime.now().year)
    }
    
    try:
        crew = Agenticshopping()
        n_iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 2
        eval_llm = sys.argv[2] if len(sys.argv) > 2 else "gpt-3.5-turbo"
        
        print(f"Testing with {n_iterations} iterations using {eval_llm}...")
        crew.crew().test(n_iterations=n_iterations, eval_llm=eval_llm, inputs=inputs)
        print("✅ Testing completed!")
        
    except Exception as e:
        raise Exception(f"An error occurred while testing: {e}")

if __name__ == "__main__":
    run()