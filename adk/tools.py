from vertexai.generative_models import Tool, FunctionDeclaration
import inspect

class FunctionTool:
    @staticmethod
    def from_function(func):
        schema = FunctionDeclaration.from_func(func)
        return Tool(function_declarations=[schema])
