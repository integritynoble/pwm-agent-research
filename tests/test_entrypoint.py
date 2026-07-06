"""Prove the installed package ADVERTISES its entry points via metadata.

NOTE: we deliberately do NOT go through pwm_agent_core.reload(); get("research")
here. AI4Science (until Task 9) still ships a builtin "research" spec, which
wins the name collision on reload() and would mask this package's entry
points. Testing importlib.metadata.entry_points() directly proves the
package's own advertisement is correct regardless of that collision.
"""

from importlib.metadata import entry_points


def test_spec_entry_point_advertised():
    eps = [e for e in entry_points(group="pwm_agent.specs") if e.name == "research"]
    assert eps, "research spec entry point not advertised"
    agent = eps[0].load()
    from pwm_agent_core import AgentSpec

    assert isinstance(agent, AgentSpec) and agent.name == "research"


def test_bundle_entry_point_advertised():
    eps = [e for e in entry_points(group="pwm_agent.bundles") if e.name == "research"]
    assert eps, "research bundle entry point not advertised"
    fn = eps[0].load()
    assert callable(fn)  # register_bundles
