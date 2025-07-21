from agents.stream_events import RawResponsesStreamEvent
from openai.types.responses import (
    ResponseTextDeltaEvent,
    ResponseOutputItemDoneEvent,
    ResponseFunctionToolCall,
    ResponseOutputMessage,
    ResponseErrorEvent,
)
from message import MessageCollection, AgentMessage, ToolMessage

dummy_events: list[RawResponsesStreamEvent] = [
    # should be matched
    RawResponsesStreamEvent(
        data=ResponseTextDeltaEvent(
            delta="delta",
            content_index=0,
            item_id="item_1",
            output_index=0,
            sequence_number=1,
            type="response.output_text.delta",
        )
    ),
    # shouldn't be matched: different RawResponsesStreamEvent.data type
    RawResponsesStreamEvent(
        data=ResponseErrorEvent(
            message="Error message", sequence_number=3, type="error"
        )
    ),
    # should be matched
    RawResponsesStreamEvent(
        data=ResponseOutputItemDoneEvent(
            item=ResponseFunctionToolCall(
                arguments="{}",
                call_id="call_1",
                name="function_name",
                type="function_call",
            ),
            output_index=0,
            sequence_number=2,
            type="response.output_item.done",
        )
    ),
    # shouldn't be matched: different ResponseOutputItemDoneEvent.item type
    RawResponsesStreamEvent(
        data=ResponseOutputItemDoneEvent(
            item=ResponseOutputMessage(
                id="msg_1",
                content=[],
                role="assistant",
                status="completed",
                type="message",
            ),
            output_index=0,
            sequence_number=2,
            type="response.output_item.done",
        )
    ),
]


message_content: str = ""
agent_message: AgentMessage | None = None
message_collection = MessageCollection()

for event in dummy_events:
    match event:
        case RawResponsesStreamEvent(data=ResponseTextDeltaEvent(delta=delta)):
            print("Handle RawResponsesStreamEvent(data=ResponseTextDeltaEvent(...))")
            message_content += delta
            if message_content:
                if not agent_message:
                    agent_message = AgentMessage(message_content)
                    message_collection.add_message(agent_message)
                else:
                    agent_message.update(message_content)
        case RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item=item)) if (
            isinstance(item, ResponseFunctionToolCall)
        ):
            print(
                "Handle RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item=ResponseFunctionToolCall(...)))"
            )
            tool_name = item.name
            last_tool_message = ToolMessage(tool_name, item.arguments)
            message_collection.add_message(last_tool_message)
        # Catch other cases for debugging
        case RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item=item)):
            print(
                f"Unhandled case: RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item={type(item).__name__}))"
            )
        case RawResponsesStreamEvent(data=data):
            print(
                f"Unhandled case: RawResponsesStreamEvent(data={type(data).__name__})"
            )

print(message_collection.messages)
