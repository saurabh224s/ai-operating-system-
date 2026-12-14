"""Command-line entry point."""

from __future__ import annotations

import argparse

from aos import Agent, LocalRunner, MemoryStore


def main() -> None:
    parser = argparse.ArgumentParser(prog="aos", description="AI Operating System starter CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="run the offline demo")
    ask = sub.add_parser("run", help="run a task with the local runner")
    ask.add_argument("task")
    args = parser.parse_args()

    if args.command == "demo":
        with MemoryStore(":memory:") as memory:
            memory.add("AOS is modular, local-first, and explicit about tool permissions.")
            agent = Agent("demo-agent", LocalRunner(), memory=memory)
            result = agent.run("Explain the project principles")
            print(result.output)
    elif args.command == "run":
        agent = Agent("local-agent", LocalRunner())
        print(agent.run(args.task).output)


if __name__ == "__main__":
    main()
