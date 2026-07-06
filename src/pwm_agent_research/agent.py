from pwm_agent_core import AgentSpec
from .prompts import RESEARCH_PROMPT

AGENT = AgentSpec(
    name="research",
    tier="science",
    category="core",
    title="Research",
    description="PWM-grounded science agent: principles, specs, benchmarks, solutions.",
    keywords=("science", "pwm", "benchmark", "solution", "principle"),
    system_prompt=RESEARCH_PROMPT,
    capabilities=("pwm-actions", "pwm-data", "onboarding", "compute-providers",
                  "ci-algorithms", "forward-model", "science-router"),
    order=2,
)
