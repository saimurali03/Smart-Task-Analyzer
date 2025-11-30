from datetime import date

class CircularDependencyError(Exception):
    pass

def detect_cycle(task_map):
    visited = set()
    stack = set()

    def dfs(node):
        if node in stack:
            raise CircularDependencyError("Circular dependency detected")

        if node in visited:
            return

        visited.add(node)
        stack.add(node)

        for dep in task_map[node].get("dependencies", []):
            if dep in task_map:
                dfs(dep)

        stack.remove(node)

    for node in task_map:
        dfs(node)


def compute_scores(task_list, strategy="balance"):
    task_map = {i: dict(task) for i, task in enumerate(task_list)}
    detect_cycle(task_map)

    results = []
    today = date.today()

    for idx, task in task_map.items():

        # Fix: handle due_date correctly (string OR date object)
        due_date = task["due_date"]
        if isinstance(due_date, str):
            due = date.fromisoformat(due_date)
        else:
            due = due_date  # already a date object

        days_left = (due - today).days

        urgency = max(0, 100 - days_left * 5)
        importance = task["importance"] * 10
        effort = max(0, 30 - task["estimated_hours"] * 3)
        reverse_dep = sum(1 for t in task_list if idx in t.get("dependencies", []))
        dependency_score = reverse_dep * 15

        # Strategies
        if strategy == "fastest":
            score = (30 - task["estimated_hours"]) * 10
            explanation = "Quick tasks prioritized."
        elif strategy == "impact":
            score = importance
            explanation = "High importance prioritized."
        elif strategy == "deadline":
            score = urgency
            explanation = "Urgent tasks prioritized."
        else:
            score = urgency + importance + effort + dependency_score
            explanation = "Balanced priority score."

        results.append({
            **task,
            "index": idx,
            "score": round(score, 2),
            "explanation": explanation,
        })

    return sorted(results, key=lambda x: x["score"], reverse=True)
