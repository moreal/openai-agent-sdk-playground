Result
------

```
$ python3 main.py
Handle RawResponsesStreamEvent(data=ResponseTextDeltaEvent(...))
Unhandled case: RawResponsesStreamEvent(data=ResponseErrorEvent)
Handle RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item=ResponseFunctionToolCall(...)))
Unhandled case: RawResponsesStreamEvent(data=ResponseOutputItemDoneEvent(item=ResponseOutputMessage))
[<message.AgentMessage object at 0x1079b3e90>, <message.ToolMessage object at 0x1079b3ec0>]
```
