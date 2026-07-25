from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StudyTask:
    name: str
    minutes: int


def total_minutes(tasks: list[StudyTask]) -> int:
    return sum(task.minutes for task in tasks)


def longest_task(tasks: list[StudyTask]) -> StudyTask:
    return max(tasks, key=lambda task: task.minutes)


def average_minutes(tasks: list[StudyTask]) -> float:
    return total_minutes(tasks) / len(tasks)


def build_report(tasks: list[StudyTask]) -> str:
    total = total_minutes(tasks)
    longest = longest_task(tasks)
    average = average_minutes(tasks)

    lines = [
        "Study session report",
        "--------------------",
        f"Tasks completed: {len(tasks)}",
        f"Total minutes: {total}",
        f"Average task length: {average:.1f} minutes",
        f"Longest task: {longest.name} ({longest.minutes} minutes)",
        "",
        "Task breakdown:",
    ]

    for task in tasks:
        lines.append(f"- {task.name}: {task.minutes} minutes")

    return "\n".join(lines)


def main() -> None:
    tasks = [
        StudyTask("Read GitHub Docs", 10),
        StudyTask("Practice pushing changes", 12),
        StudyTask("Review README updates", 8),
    ]

    print(build_report(tasks))


if __name__ == "__main__":
    main()