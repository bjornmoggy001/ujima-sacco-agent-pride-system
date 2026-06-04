#!/usr/bin/env python
import sys
from ujima_sacco_agent_pride_system.crew import UjimaSaccoAgentPrideSystemCrew

# This main file is intended to be a way for your to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'member_name': 'sample_value',
        'county': 'sample_value',
        'occupation': 'sample_value',
        'monthly_income_kes': 'sample_value',
        'loan_amount_requested': 'sample_value',
        'loan_purpose': 'sample_value',
        'children_under_5': 'sample_value',
        'years_with_sacco': 'sample_value',
        'harvest_month': 'sample_value',
        'current_savings': 'sample_value',
        'sms_trigger': 'sample_value'
    }
    UjimaSaccoAgentPrideSystemCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'member_name': 'sample_value',
        'county': 'sample_value',
        'occupation': 'sample_value',
        'monthly_income_kes': 'sample_value',
        'loan_amount_requested': 'sample_value',
        'loan_purpose': 'sample_value',
        'children_under_5': 'sample_value',
        'years_with_sacco': 'sample_value',
        'harvest_month': 'sample_value',
        'current_savings': 'sample_value',
        'sms_trigger': 'sample_value'
    }
    try:
        UjimaSaccoAgentPrideSystemCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        UjimaSaccoAgentPrideSystemCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'member_name': 'sample_value',
        'county': 'sample_value',
        'occupation': 'sample_value',
        'monthly_income_kes': 'sample_value',
        'loan_amount_requested': 'sample_value',
        'loan_purpose': 'sample_value',
        'children_under_5': 'sample_value',
        'years_with_sacco': 'sample_value',
        'harvest_month': 'sample_value',
        'current_savings': 'sample_value',
        'sms_trigger': 'sample_value'
    }
    try:
        UjimaSaccoAgentPrideSystemCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
