def test_agent_spec_valid():
    import pwm_agent_research as pkg
    from pwm_agent_core import AgentSpec
    assert isinstance(pkg.AGENT, AgentSpec)
    assert pkg.AGENT.name == "research"
    assert pkg.AGENT.capabilities == ("pwm-actions", "pwm-data", "onboarding",
        "compute-providers", "ci-algorithms", "forward-model", "science-router")


def test_onboarding_bundle_registers():
    import pwm_agent_research as pkg
    from ai4science.harness.agents import capabilities as cap
    pkg.register_bundles()
    assert "onboarding" in cap.CAPABILITY_BUNDLES
