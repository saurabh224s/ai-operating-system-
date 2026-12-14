from aos import Agent, LocalRunner, MemoryStore, Tool, ToolRegistry
from aos.orchestration import run_pipeline
from aos.skills import discover_skills


def test_memory_add_search_delete():
    with MemoryStore(":memory:") as memory:
        record = memory.add("MCP tools should be explicitly allow-listed", scope="project")
        found = memory.search("allow-listed", scope="project")
        assert found[0].id == record.id
        assert memory.delete(record.id)
        assert memory.search("allow-listed") == []


def test_agent_uses_memory():
    with MemoryStore(":memory:") as memory:
        memory.add("The project is local-first")
        result = Agent("test", LocalRunner(), memory=memory).run("What is the project?")
        assert "local-first" in result.memories_used[0]
        assert result.agent == "test"


def test_tools_require_allow_list():
    registry = ToolRegistry()
    registry.register(Tool("add", "Add numbers", lambda a, b: a + b, required=("a", "b")))
    assert registry.call("add", {"a": 2, "b": 3}, allowed={"add"}) == 5
    try:
        registry.call("add", {"a": 2, "b": 3}, allowed=set())
    except PermissionError:
        pass
    else:
        raise AssertionError("Expected allow-list enforcement")


def test_pipeline_runs_in_order():
    result = run_pipeline([("double", lambda x: x * 2), ("increment", lambda x: x + 1)], 3)
    assert [step.output for step in result.steps] == [6, 7]


def test_example_skill_is_discovered():
    skills = discover_skills("skills")
    assert any(skill.name == "research-assistant" for skill in skills)
