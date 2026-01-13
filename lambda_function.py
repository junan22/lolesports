import json
from input_feed import InputFeed
from model import Model
from execution import Execution
from risk_management import RiskManagement


class LambdaFunction:
    def __init__(self):
        self.input_feed = InputFeed()
        self.model = Model()
        self.execution = Execution()
        self.risk_management = RiskManagement()
        
    def run(self, event):
        data = self.input_feed.process_input(event)
        model_result = self.model.calculate_model(data)
        risk_result = self.risk_management.assess_risk(model_result)
        execution_result = self.execution.execute_strategy(model_result)
        return execution_result

def lambda_handler(event, context):
    lambda_function = LambdaFunction()
    result = lambda_function.run(event)
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }