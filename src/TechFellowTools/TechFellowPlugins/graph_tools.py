"""Graph utilities provided by the TechFellowPlugins namespace package."""  # noqa: INP001

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def _materialize_graph[Node: Hashable](
    graph: Mapping[Node, Iterable[Node]],
) -> dict[Node, tuple[Node, ...]]:
    return {vertex: tuple(neighbors) for vertex, neighbors in graph.items()}


def _get_vertices[Node: Hashable](graph: Mapping[Node, Iterable[Node]]) -> set[Node]:
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)
    return vertices


def find_shortest_path[Node: Hashable](
    graph: Mapping[Node, Iterable[Node]],
    start: Node,
    destination: Node,
) -> list[Node] | None:
    """Return a shortest path in an unweighted adjacency-list graph, if one exists."""
    adjacency = _materialize_graph(graph)
    vertices = _get_vertices(adjacency)
    if start not in vertices or destination not in vertices:
        return None
    if start == destination:
        return [start]

    predecessors: dict[Node, Node] = {}
    visited = {start}
    pending = deque([start])

    while pending:
        vertex = pending.popleft()
        for neighbor in adjacency.get(vertex, ()):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            predecessors[neighbor] = vertex
            if neighbor == destination:
                path = [destination]
                while path[-1] != start:
                    path.append(predecessors[path[-1]])
                return path[::-1]
            pending.append(neighbor)

    return None


def is_graph_connected[Node: Hashable](graph: Mapping[Node, Iterable[Node]]) -> bool:
    """Return whether every vertex is reachable in an undirected adjacency list."""
    adjacency = _materialize_graph(graph)
    vertices = _get_vertices(adjacency)
    if not vertices:
        return True

    visited = set()
    pending = [next(iter(vertices))]
    while pending:
        vertex = pending.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        pending.extend(adjacency.get(vertex, ()))

    return visited == vertices
