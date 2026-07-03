import logging
from typing import Dict, Any, List, Callable, Awaitable
from app.graph.state import AgentGraphState
from app.graph.workflow import CompiledStateGraph

logger = logging.getLogger(__name__)

class GraphBuilder:
    """Builder pattern interface for constructing state machines and compiling workflows."""
    def __init__(self):
        self._nodes: Dict[str, Callable[[AgentGraphState], Awaitable[AgentGraphState]]] = {}
        self._edges: List[tuple] = []
        self._conditional_edges: Dict[str, Callable[[AgentGraphState], str]] = {}
        self._entry_point: str = ""

    def add_node(self, label: str, func: Callable[[AgentGraphState], Awaitable[AgentGraphState]]) -> "GraphBuilder":
        self._nodes[label] = func
        logger.debug(f"Registered node: '{label}' in GraphBuilder")
        return self

    def add_edge(self, from_node: str, to_node: str) -> "GraphBuilder":
        self._edges.append((from_node, to_node))
        logger.debug(f"Registered edge: '{from_node}' ──> '{to_node}'")
        return self

    def set_entry_point(self, label: str) -> "GraphBuilder":
        self._entry_point = label
        logger.debug(f"Set entry point to node: '{label}'")
        return self

    def compile(self) -> CompiledStateGraph:
        """Assembles state configs and returns executable CompiledStateGraph engine."""
        logger.info("Assembling and compiling multi-agent state graph...")
        # Instantiates standard runtime model
        compiled_graph = CompiledStateGraph()
        return compiled_graph
