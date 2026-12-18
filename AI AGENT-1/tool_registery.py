
class ToolRegistry:

    def __init__(self):
        self.functions = {}
        self.schemas = []

    def register_tool(self, name, description, function, parameters):

        self.functions[name] = function

        schema = {
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": parameters
            }
        }

        self.schemas.append(schema)

    def get_tools(self):
        return self.schemas

    def execute_tool(self, name, arguments):

        function = self.functions.get(name)

        if function is None:
            return f"Error: Tool '{name}' not found."

        return function(**arguments)
