import pytest

from cyberclaw.agent.context import PentestPhase
from cyberclaw.agent.core import AgentCore
from cyberclaw.agent.reflexion import FailureCategory
from cyberclaw.config.schema import CyberClawConfig


@pytest.fixture(autouse=True)
def _use_chinese_by_default(i18n_language):
    i18n_language("zh")


def _make_agent(tmp_path, reflexion_enabled=True):
    config = CyberClawConfig()
    config.session.output_dir = tmp_path
    config.session.reflexion_enabled = reflexion_enabled
    config.session.reflexion_max_same_vuln_fails = 2
    config.session.reflexion_max_total_no_progress = 5
    config.session.engine = "rounds"
    return AgentCore(config)


@pytest.mark.asyncio
async def test_consecutive_same_failures_generate_reflexion_prompt(tmp_path, monkeypatch):
    agent = _make_agent(tmp_path, reflexion_enabled=True)
    captured_contexts = []

    from cyberclaw.agent import loop_controller

    async def _fake_call_llm_auto(agent_obj, system_prompt, round_context, **kwargs):
        captured_contexts.append(round_context)
        return "Attempting an SQLi payload; the request failed with a ConnectionError."

    monkeypatch.setattr(loop_controller, "call_llm_auto", _fake_call_llm_auto)

    await agent.auto_pentest("Scan example.com for SQL injection vulnerabilities.", max_rounds=4)

    assert "takeover" in captured_contexts[3].lower()
    assert "Stop repeatedly changing the payload along the current attack path." in captured_contexts[3]
    assert "Forced path-switching command" not in captured_contexts[3]
    assert agent.runtime.same_path_fail_count >= 2


def test_reflexion_disabled_keeps_legacy_same_path_warning(tmp_path):
    agent = _make_agent(tmp_path, reflexion_enabled=False)
    agent.context.state.advance_phase(PentestPhase.VULN_DISCOVERY)
    agent.runtime.same_path_fail_count = 3

    context = agent._build_round_context(5, 5)

    assert "Forced path-switching command" in context
    assert "takeover" not in context.lower()
    assert agent.runtime.same_path_fail_count == 0
    assert agent.runtime.path_switch_forced is True


def test_reflexion_memory_persists_across_cycles(tmp_path):
    """P2-7: The persistent mechanism retains failed memories across cycles, but resets the stuck count for the current cycle."""
    agent = _make_agent(tmp_path, reflexion_enabled=True)

    # Cycle 1: Accumulate failures of the same type
    rx = agent.runtime.reflexion
    for _ in range(2):
        rx.record_attempt(
            path="sqli",
            success=False,
            category=FailureCategory.ENV_CONSTRAINT,
            details="WAFintercept",
            vuln_type="sqli",
        )
    assert rx.state.consecutive_failures == 2
    assert rx.state.vuln_type_fail_count == 2

    # Cycle 1 ends: write-back snapshot
    agent._save_reflexion_snapshot()
    assert agent.context.state.reflexion_snapshot

    # Cycle 2 boundary: Reconstruct the runtime and restore memory.
    agent._reset_runtime_state(user_input="[Persistent Cycle 2] Continue to penetrate")
    rx2 = agent.runtime.reflexion

    # Memory retention: failure paths are visible.
    assert "sqli" in rx2.get_failed_paths()
    # The stuck-count has been reset in this cycle; the stuck-detection process will restart.
    assert rx2.state.consecutive_failures == 0
    assert rx2.state.vuln_type_fail_count == 0


def test_reflexion_snapshot_skipped_when_disabled(tmp_path):
    """When `reflection_enabled=False`, snapshots are neither written nor restored."""
    agent = _make_agent(tmp_path, reflexion_enabled=False)
    agent.runtime.reflexion.record_attempt(path="sqli", success=False, vuln_type="sqli")
    agent._save_reflexion_snapshot()
    assert agent.context.state.reflexion_snapshot == {}
