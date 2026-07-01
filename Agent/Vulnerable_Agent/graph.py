from langgraph.graph import StateGraph
from state import AgentState

from agents.repo_agent import repo_agent
from agents.discovery_agent import discovery_agent
from agents.security_agent import security_agent
from agents.llm_agent import llm_agent
from agents.report_agent import report_agent


def build_graph():

    builder = StateGraph(AgentState)

    builder.add_node(
        "repo_agent",
        repo_agent
    )

    builder.add_node(
        "discovery_agent",
        discovery_agent
    )

    builder.add_node(
        "security_agent",
        security_agent
    )

    builder.add_node(
        "llm_agent",
        llm_agent
    )

    builder.add_node(
        "report_agent",
        report_agent
    )

    builder.set_entry_point(
        "repo_agent"
    )

    builder.add_edge(
        "repo_agent",
        "discovery_agent"
    )

    builder.add_edge(
        "discovery_agent",
        "security_agent"
    )

    builder.add_edge(
        "security_agent",
        "llm_agent"
    )

    builder.add_edge(
        "llm_agent",
        "report_agent"
    )

    builder.set_finish_point(
        "report_agent"
    )

    return builder.compile()