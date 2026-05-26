from __future__ import annotations

from collections import defaultdict, deque

from src.agents.base_agent import AtomicTask


class DependencyGraph:
    def __init__(self) -> None:
        self._tasks: dict[str, AtomicTask] = {}
        self._children: dict[str, set[str]] = defaultdict(set)
        self._indegree: dict[str, int] = {}

    def build(self, tasks: list[AtomicTask]) -> None:
        self._tasks = {task.id: task for task in tasks}
        self._children = defaultdict(set)
        self._indegree = {task.id: len(task.dependencies) for task in tasks}
        for task in tasks:
            for dependency in task.dependencies:
                if dependency not in self._tasks:
                    raise ValueError(f"Unknown dependency: {dependency}")
                self._children[dependency].add(task.id)
        self._validate_acyclic()

    def topological_levels(self) -> list[list[AtomicTask]]:
        indegree = dict(self._indegree)
        queue = deque(sorted(task_id for task_id, degree in indegree.items() if degree == 0))
        levels: list[list[AtomicTask]] = []
        while queue:
            current_level_ids = list(queue)
            queue.clear()
            levels.append([self._tasks[task_id] for task_id in current_level_ids])
            for task_id in current_level_ids:
                for child in sorted(self._children.get(task_id, set())):
                    indegree[child] -= 1
                    if indegree[child] == 0:
                        queue.append(child)
        if sum(len(level) for level in levels) != len(self._tasks):
            raise ValueError("Dependency graph contains a cycle")
        return levels

    def _validate_acyclic(self) -> None:
        self.topological_levels()
