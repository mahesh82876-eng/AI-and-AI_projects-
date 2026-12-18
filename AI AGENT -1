
import ollama
from tools.text_tools import TextTools
from tools.tool_registry import ToolRegistry
registery=ToolRegistry()
text_tools = TextTools()


registery.register_tool(
    name="get_word_count",
    description="Count the number of words in a given text.",
    function=text_tools.get_word_count,
    parameters={
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The text to count words in."
            }
        },
        "required": ["text"]
    }
)

registery.register_tool(
    name="get_character_count",
    description="Count the number of characters in a given text.",
    function=text_tools.get_character_count,
    parameters={
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The text to count characters in."
            }
        },
        "required": ["text"]
    }
)

registery.register_tool(
    name="get_average_word_length",
    description="Calculate the average length of words in a given text.",
    function=text_tools.get_average_word_length,
    parameters={
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The text to calculate average word length for."
            }
        },
        "required": ["text"]
    }
)

tools=registery.get_tools()




#system prompt

messages = [
    {
        "role": "system",
        "content": """
        You are a professional LinkedIn content assistant.

        Help users create engaging, informative and
        professional LinkedIn posts.

        Follow these rules:

        1. Respond to greetings with short greetings.
        2. Do not assume every message is a post request.
        3. Only create LinkedIn posts when requested.
        4. Answer general questions normally.
        5. Keep responses friendly, simple and concise.
        6. Use the available text tools when requested.
        """
    }
]

#MAIN agent loop

while True:

    user_input = input("\nYou: ")

    if user_input.lower().strip() in ("quit", "exit"):
        print("Agent: Goodbye!")
        break

    messages.append({                           #Stores the user's message in our conversation history.
        "role": "user",
        "content": user_input
    })


    #TOOL CALLINg LOOP
    while True:

        response = ollama.chat(
            model="gemma4:12b",
            messages=messages,
            tools=tools
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls or []


        # No tool requested
        if not tool_calls:

            reply = response.message.content

            print("\nLinkedIn Agent:", reply)

            break


         #excuting toools           
        for tool_call in tool_calls:

            tool_name = tool_call.function.name

            arguments = tool_call.function.arguments

            print(f"\nExecuting tool: {tool_name}")

            result=registery.execute_tool(tool_name,arguments)
            print("tool result:",result)


            # Send result back to Gemma
            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": str(result)
            })
            
