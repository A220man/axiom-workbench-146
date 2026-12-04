#!/usr/bin/env python3
"""brainstorming skill - generates plan directory structure."""

import sys
import os
from datetime import datetime


def main():
    if len(sys.argv) < 2:
        print("Usage: brainstorming <topic>", file=sys.stderr)
        sys.exit(1)

    topic = sys.argv[1]
    date_str = datetime.now().strftime("%Y-%m-%d")
    # Create directory: docs/plans/<date>-<topic>-design/
    dir_name = f"{date_str}-{topic}-design"
    base_dir = os.path.join("docs", "plans", dir_name)
    os.makedirs(base_dir, exist_ok=True)

    # Create overview.md with task list
    overview_path = os.path.join(base_dir, "overview.md")
    with open(overview_path, "w") as f:
        f.write(f"# Implementation Plan: {topic}\n\n")
        f.write(f"Date: {date_str}\n\n")
        f.write("## Task List\n\n")
        f.write("- Task 1: [Task description]\n")
        f.write("- Task 2: [Task description]\n")
        f.write("- Task 3: [Task description]\n")
        f.write("- Task 4: [Task description]\n")
        f.write("- Task 5: [Task description]\n")
        f.write("- Task 6: [Task description]\n")
        f.write("- Task 7: [Task description]\n")
        f.write("- Task 8: [Task description]\n")

    # Create task files (empty templates)
    for i in range(1, 9):
        task_path = os.path.join(base_dir, f"task-{i:03d}.md")
        with open(task_path, "w") as f:
            f.write(f"# Task {i}: [Description]\n\n")
            f.write("## Steps\n\n")
            f.write("- [ ] Step 1: [description]\n")
            f.write("- [ ] Step 2: [description]\n")
            f.write("- [ ] Step 3: [description]\n")
            f.write("- [ ] Step 4: [description]\n")
            f.write("- [ ] Step 5: [description]\n")

    print(f"Plan created at: {base_dir}")


if __name__ == "__main__":
    main()
