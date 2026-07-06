from pwm_agent_core import register_agent_bundle
from .agent import AGENT
from .tools.onboard_tools import onboard_tools


def register_bundles() -> None:
    """Called by core's registry reload via the pwm_agent.bundles entry point."""
    register_agent_bundle("onboarding", lambda ctx: list(onboard_tools()))


# Register on import too, so standalone boot (which imports AGENT directly) has
# the bundle available even before a full registry reload.
register_bundles()

__all__ = ["AGENT", "register_bundles"]
