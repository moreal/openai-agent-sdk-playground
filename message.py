class Message: ...


class AgentMessage(Message):
    def __init__(self, content: str):
        self.content = content

    def update(self, content: str):
        self.content = content


class ToolMessage(Message):
    def __init__(self, tool_name: str, arguments: str):
        self.tool_name = tool_name
        self.arguments = arguments


class MessageCollection:
    def __init__(self):
        self.messages = []

    def add_message(self, message: Message):
        self.messages.append(message)
