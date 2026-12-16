"""Helpers for inspecting ADK workflow events."""
from google.adk import Event


def print_event(event: Event, verbose: bool = False) -> None:
    node_info = getattr(event, "node_info", None)
    print("Node ID:", getattr(node_info, "path", "unknown"))
    if not verbose:
        return

    if event.is_final_response():
        if event.actions and event.actions.state_delta:
            print("state_delta:", event.actions.state_delta)
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print("text:", part.text)
