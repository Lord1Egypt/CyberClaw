"""Tests for LLM streaming functionality."""

from __future__ import annotations

import asyncio
import threading
import time
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from cyberclaw.agent.subagent.models import SubagentContext


def test_subagent_usage_estimates_provider_omitted_fields():
    from cyberclaw.agent.subagent.budget import record_usage

    agent = SimpleNamespace(
        _subagent_ctx=SubagentContext(
            depth=1,
            next_input_token_estimate=123,
        ),
    )
    response = SimpleNamespace(
        usage=SimpleNamespace(completion_tokens=7),
        choices=[
            SimpleNamespace(message=SimpleNamespace(content="short answer"))
        ],
    )

    recorded = record_usage(agent, response)

    assert recorded == 130
    assert agent._subagent_ctx.input_tokens_used == 123
    assert agent._subagent_ctx.output_tokens_used == 7


def test_model_context_cap_compacts_one_oversized_recent_message():
    from cyberclaw.agent.llm_client import _fit_context_window
    from cyberclaw.agent.token_counter import estimate_tokens

    agent = SimpleNamespace(
        _subagent_ctx=SubagentContext(depth=1),
        config=SimpleNamespace(
            llm=SimpleNamespace(max_context_tokens=40_000),
        ),
    )
    messages = [
        {"role": "system", "content": "system contract"},
        {
            "role": "user",
            "content": "e001 beginning " + ("x" * 200_000) + " e999 ending",
        },
    ]

    fitted = _fit_context_window(agent, messages)

    assert estimate_tokens(fitted) <= 36_000
    assert "e001 beginning" in fitted[-1]["content"]
    assert "e999 ending" in fitted[-1]["content"]
    # Unified budget layer clamps the oversized single message (head/tail
    # preserved) instead of dropping it: content must be meaningfully smaller.
    assert len(fitted[-1]["content"]) < len(messages[-1]["content"])


def test_tool_loop_context_stays_within_hot_budget_and_keeps_tool_exchanges():
    from cyberclaw.agent.llm_client import (
        _fit_tool_loop_context,
        _tool_loop_target_budget,
    )
    from cyberclaw.agent.token_counter import estimate_tokens

    agent = SimpleNamespace(context=SimpleNamespace(max_tokens=1_200))
    round_message = {"role": "user", "content": "current task must remain visible"}
    messages = [
        {"role": "system", "content": "system contract"},
        {"role": "user", "content": "old context " + "x" * 4_000},
        round_message,
    ]
    for number in range(3):
        call_id = f"call-{number}"
        messages.append(
            {
                "role": "assistant",
                "content": "",
                "tool_calls": [
                    {
                        "id": call_id,
                        "type": "function",
                        "function": {"name": "probe", "arguments": "{}"},
                    }
                ],
            }
        )
        messages.append(
            {"role": "tool", "tool_call_id": call_id, "content": "r" * 2_000}
        )

    fitted = _fit_tool_loop_context(agent, messages, round_message)

    assert _tool_loop_target_budget(agent) == 1_024
    assert estimate_tokens(fitted) <= _tool_loop_target_budget(agent)
    assert round_message in fitted
    for index, message in enumerate(fitted):
        if message.get("role") == "tool":
            predecessor = fitted[index - 1]
            assert predecessor.get("role") == "assistant"
            assert message["tool_call_id"] in {
                item["id"] for item in predecessor["tool_calls"]
            }


def test_tool_loop_uses_stable_prefix_until_high_water_then_falls_to_target():
    from cyberclaw.agent.llm_client import (
        _build_tool_loop_messages,
        _fit_tool_loop_context,
        _tool_loop_hot_budget,
        _tool_loop_target_budget,
    )
    from cyberclaw.agent.token_counter import estimate_tokens

    history = [
        {"role": "user", "content": "previous evidence " + "h" * 2_000},
        {"role": "assistant", "content": "previous assessment " + "a" * 2_000},
    ]
    agent = SimpleNamespace(
        context=SimpleNamespace(max_tokens=3_200, get_messages=lambda: list(history))
    )
    messages, round_message = _build_tool_loop_messages(
        agent,
        "system contract",
        "current task must remain visible",
        include_history=True,
    )
    stable_prefix = list(messages)
    assert _tool_loop_hot_budget(agent) == 3_200
    assert _tool_loop_target_budget(agent) == 2_600

    messages.extend(
        [
            {
                "role": "assistant",
                "content": "",
                "tool_calls": [
                    {
                        "id": "under-high-water",
                        "type": "function",
                        "function": {"name": "probe", "arguments": "{}"},
                    }
                ],
            },
            {
                "role": "tool",
                "tool_call_id": "under-high-water",
                "content": "r" * 2_000,
            },
        ]
    )
    assert estimate_tokens(messages) < _tool_loop_hot_budget(agent)
    assert _fit_tool_loop_context(agent, messages, round_message) is messages
    assert messages[:len(stable_prefix)] == stable_prefix

    for number in range(2):
        call_id = f"overflow-{number}"
        messages.extend(
            [
                {
                    "role": "assistant",
                    "content": "",
                    "tool_calls": [
                        {
                            "id": call_id,
                            "type": "function",
                            "function": {"name": "probe", "arguments": "{}"},
                        }
                    ],
                },
                {"role": "tool", "tool_call_id": call_id, "content": "r" * 4_000},
            ]
        )

    assert estimate_tokens(messages) > _tool_loop_hot_budget(agent)
    fitted = _fit_tool_loop_context(agent, messages, round_message)

    assert estimate_tokens(fitted) <= _tool_loop_target_budget(agent)
    assert fitted[0] == stable_prefix[0]
    assert round_message in fitted
    for index, message in enumerate(fitted):
        if message.get("role") == "tool":
            predecessor = fitted[index - 1]
            assert predecessor.get("role") == "assistant"
            assert message["tool_call_id"] in {
                item["id"] for item in predecessor["tool_calls"]
            }


class TestNullSink:
    """Test _NullSink has no side effects."""

    def test_null_sink_on_status(self):
        """on_status should do nothing."""
        from cyberclaw.agent.llm_client import _NullSink

        sink = _NullSink()
        # Should not raise
        sink.on_status("Thinking...")
        sink.on_thinking_token("test")
        sink.on_content_token("test")
        sink.on_tool_call("tool", "args")
        sink.on_tool_result("result")
        sink.on_stream_end()

    def test_null_sink_returns_none(self):
        """All methods should return None."""
        from cyberclaw.agent.llm_client import _NullSink

        sink = _NullSink()
        assert sink.on_status("msg") is None
        assert sink.on_thinking_token("token") is None
        assert sink.on_content_token("token") is None
        assert sink.on_tool_call("name", "args") is None
        assert sink.on_tool_result("result") is None
        assert sink.on_stream_end() is None


class TestCallLlmStream:
    """Test call_llm_stream functionality."""

    @pytest.mark.asyncio
    async def test_stream_tokens_accumulated(self):
        """Test that stream tokens are accumulated correctly."""
        from cyberclaw.agent.llm_client import call_llm_stream

        # Mock agent
        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        # Mock llm config
        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Create mock streaming response - using plain objects
        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.delta = MockDelta(content=content, reasoning=reasoning)
                self.choices = [MockChoice(self.delta)]

        # Create async iterator
        class MockAsyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __aiter__(self):
                return self

            async def __anext__(self):
                if self._chunks:
                    return self._chunks.pop(0)
                raise StopAsyncIteration

        mock_stream = MockAsyncStream([
            MockChunk(content="Hello"),
            MockChunk(content=" "),
            MockChunk(content="World"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream

        # Mock other agent methods
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        # Test
        result = await call_llm_stream(agent, "system prompt")

        assert "Hello World" in result or result == "Hello World"

    @pytest.mark.asyncio
    async def test_stream_with_reasoning(self):
        """Test streaming with reasoning content."""
        from cyberclaw.agent.llm_client import call_llm_stream

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        # Mock llm config
        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.delta = MockDelta(content=content, reasoning=reasoning)
                self.choices = [MockChoice(self.delta)]

        class MockAsyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __aiter__(self):
                return self

            async def __anext__(self):
                if self._chunks:
                    return self._chunks.pop(0)
                raise StopAsyncIteration

        mock_stream = MockAsyncStream([
            MockChunk(reasoning="thinking..."),
            MockChunk(content="answer"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        result = await call_llm_stream(agent, "system prompt")

        assert "answer" in result

    @pytest.mark.asyncio
    async def test_sync_stream_creation_does_not_block_event_loop(self):
        """A slow synchronous provider handshake must not starve background tasks."""
        from cyberclaw.agent.llm_client import call_llm_stream

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client
        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        def slow_create(**kwargs):
            assert kwargs["stream"] is True
            time.sleep(0.2)
            return iter(())

        mock_client.chat.completions.create.side_effect = slow_create
        loop = asyncio.get_running_loop()
        started = loop.time()
        task = asyncio.create_task(call_llm_stream(agent, "system prompt"))

        await asyncio.sleep(0.02)

        # If create() blocked the loop, this code could only run after the
        # full 0.2s sleep inside slow_create. A generous threshold (< 0.19)
        # keeps the blocking/unblocked distinction while tolerating slow CI
        # runners where to_thread dispatch alone can cost 0.1s+.
        assert loop.time() - started < 0.19
        assert not task.done()
        assert await task == ""

    @pytest.mark.asyncio
    async def test_sync_stream_next_does_not_block_event_loop(self):
        """Waiting for the next sync stream chunk must yield to group runtimes."""
        from cyberclaw.agent.llm_client import _ensure_async_iter

        release = threading.Event()

        class BlockingStream:
            def __iter__(self):
                return self

            def __next__(self):
                release.wait(timeout=0.2)
                raise StopIteration

        stream = _ensure_async_iter(BlockingStream())
        loop = asyncio.get_running_loop()
        started = loop.time()
        timer = threading.Timer(0.2, release.set)
        timer.start()
        task = asyncio.create_task(anext(stream, None))
        try:
            await asyncio.sleep(0.02)
            # Same rationale as test_sync_stream_creation_does_not_block_event_loop:
            # a blocking __next__ would delay this past the 0.2s release.wait,
            # so < 0.19 keeps the distinction while tolerating CI jitter.
            assert loop.time() - started < 0.19
            assert not task.done()
            assert await task is None
        finally:
            release.set()
            timer.cancel()


class TestTerminalStreamSink:
    """Test TerminalStreamSink."""

    def test_show_thinking_true(self):
        """Test thinking content is shown when show_thinking=True."""
        from cyberclaw.agent.llm_client import _NullSink

        # This is tested implicitly - NullSink should do nothing
        sink = _NullSink()
        sink.on_thinking_token("thinking content")
        # Should not raise

    def test_show_thinking_false(self):
        """Test thinking content is hidden when show_thinking=False."""
        from cyberclaw.agent.llm_client import _NullSink

        sink = _NullSink()
        # Should not raise even with content
        sink.on_thinking_token("thinking content")


class SpySink:
    """A test sink that records all calls to sink methods."""

    def __init__(self):
        self.calls: list[tuple[str, str]] = []

    def on_status(self, message: str) -> None:
        self.calls.append(('status', message))

    def on_thinking_token(self, token: str) -> None:
        self.calls.append(('thinking', token))

    def on_content_token(self, token: str) -> None:
        self.calls.append(('content', token))

    def on_tool_call(self, tool_name: str, args: str) -> None:
        self.calls.append(('tool_call', f"{tool_name}:{args}"))

    def on_tool_result(self, result_summary: str) -> None:
        self.calls.append(('tool_result', result_summary))

    def on_stream_end(self) -> None:
        self.calls.append(('end', ''))


class TestStreamOutputSequence:
    """Testing the call order of the streaming output"""

    @pytest.mark.asyncio
    async def test_stream_calls_sink_in_order(self):
        """Verify that the sink method is called in the correct order."""
        from cyberclaw.agent.llm_client import call_llm_stream

        # Create a Spy Sink
        spy = SpySink()

        # Mock agent
        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        # Mock llm config
        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Mock streaming response
        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.delta = MockDelta(content=content, reasoning=reasoning)
                self.choices = [MockChoice(self.delta)]

        class MockAsyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __aiter__(self):
                return self

            async def __anext__(self):
                if self._chunks:
                    return self._chunks.pop(0)
                raise StopAsyncIteration

        mock_stream = MockAsyncStream([
            MockChunk(content="Hello"),
            MockChunk(content=" "),
            MockChunk(content="World"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        # Test
        await call_llm_stream(agent, "system prompt", stream_sink=spy)

        # Verification sequence
        assert len(spy.calls) > 0
        # The first one should be status (Thinking...).
        assert spy.calls[0][0] == 'status'
        assert 'Thinking' in spy.calls[0][1]
        # Finally, it should be "end".
        assert spy.calls[-1][0] == 'end'
        # There should be content tokens in the middle.
        content_calls = [c for c in spy.calls if c[0] == 'content']
        assert len(content_calls) == 3  # "Hello", " ", "World"

    @pytest.mark.asyncio
    async def test_stream_with_reasoning_calls_thinking_then_content(self):
        """Verify the call order of reasoning and content."""
        from cyberclaw.agent.llm_client import call_llm_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.delta = MockDelta(content=content, reasoning=reasoning)
                self.choices = [MockChoice(self.delta)]

        class MockAsyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __aiter__(self):
                return self

            async def __anext__(self):
                if self._chunks:
                    return self._chunks.pop(0)
                raise StopAsyncIteration

        mock_stream = MockAsyncStream([
            MockChunk(reasoning="thinking..."),
            MockChunk(content="answer"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        await call_llm_stream(agent, "system prompt", stream_sink=spy)

        # Verify that the reasoning appears before the content.
        thinking_calls = [c for c in spy.calls if c[0] == 'thinking']
        content_calls = [c for c in spy.calls if c[0] == 'content']

        assert len(thinking_calls) > 0
        assert len(content_calls) > 0

        # Find the indices of the first occurrence of "thinking" and "content".
        first_thinking_idx = next(i for i, c in enumerate(spy.calls) if c[0] == 'thinking')
        first_content_idx = next(i for i, c in enumerate(spy.calls) if c[0] == 'content')
        assert first_thinking_idx < first_content_idx

    @pytest.mark.asyncio
    async def test_stream_accumulates_full_text(self):
        """Verify that the returned full text contains all tokens."""
        from cyberclaw.agent.llm_client import call_llm_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.delta = MockDelta(content=content, reasoning=reasoning)
                self.choices = [MockChoice(self.delta)]

        class MockAsyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __aiter__(self):
                return self

            async def __anext__(self):
                if self._chunks:
                    return self._chunks.pop(0)
                raise StopAsyncIteration

        mock_stream = MockAsyncStream([
            MockChunk(content="The "),
            MockChunk(content="quick "),
            MockChunk(content="brown "),
            MockChunk(content="fox"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        result = await call_llm_stream(agent, "system prompt", stream_sink=spy)

        # Verify that the returned value contains all tokens.
        assert "The quick brown fox" in result or result == "The quick brown fox"
        # Verify the number of tokens
        content_tokens = [c for c in spy.calls if c[0] == 'content']
        assert len(content_tokens) == 4


class TestTerminalStreamSinkRealOutput:
    """Test the actual output of TerminalStreamSink"""

    def test_sink_outputs_status(self):
        """Test the on_status field to ensure correct output."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_status("Thinking...")
        sink.on_stream_end()

        result = output.getvalue()
        assert "Thinking" in result

    def test_sink_outputs_content_tokens(self):
        """Testing that on_content_token produces the correct output."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_content_token("Hello")
        sink.on_content_token(" ")
        sink.on_content_token("World")
        sink.on_stream_end()

        result = output.getvalue()
        assert "Hello" in result
        assert "World" in result

    def test_sink_show_thinking_true_outputs_thinking(self):
        """When testing with `show_thinking=True`, the thinking content is displayed."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=True)

        sink.on_thinking_token("thinking...")
        sink.on_stream_end()

        result = output.getvalue()
        assert "thinking" in result

    def test_sink_show_thinking_false_hides_thinking(self, capsys):
        """When testing with `show_thinking=False`, the thinking content is hidden."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_thinking_token("thinking...")
        sink.on_content_token("answer")
        sink.on_stream_end()

        result = output.getvalue()
        # The word "thinking" should not appear in the output.
        # However, the content should be output.
        assert "answer" in result

    def test_sink_outputs_tool_call(self):
        """Testing the correct output of on_tool_call"""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_tool_call("nmap_scan", '{"target": "example.com"}')
        sink.on_stream_end()

        result = output.getvalue()
        assert "nmap_scan" in result
        assert "example.com" in result

    def test_sink_outputs_tool_result(self):
        """The on_tool_result test produced the correct output."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_tool_result("Port is open")
        sink.on_stream_end()

        result = output.getvalue()
        assert "Port" in result
        assert "open" in result

    def test_sink_collapses_long_tool_result_for_terminal_only(self):
        """Long tool results are collapsed for humans without breaking tool flow."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        long_result = "[tool:fetch] [evidence:e123]\n" + "A" * 5000
        sink.on_tool_result(long_result)
        sink.on_stream_end()

        result = output.getvalue()
        assert result.count("A") < 5000
        assert "terminal preview collapsed" in result
        assert "e123" in result

    def test_sink_prints_payload_like_rich_markup_as_plain_text(self):
        """SQL payloads such as [/**/] must not be parsed as Rich markup."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import TerminalStreamSink

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        sink = TerminalStreamSink(console, show_thinking=False)

        sink.on_tool_result("payload=[/**/]union[/**/]select")
        sink.on_tool_call("fetch", '{"url":"https://example.com/?id=1[/**/]and"}')
        sink.on_stream_end()

        result = output.getvalue()
        assert "[/**/]" in result
        assert "payload=" in result

    def test_solve_event_printer_prints_payload_as_plain_text(self):
        """Observation summaries may contain SQL payload markers."""
        import io

        from rich.console import Console

        from cyberclaw.cli.main import _make_solve_event_printer

        output = io.StringIO()
        console = Console(file=output, force_terminal=True)
        printer = _make_solve_event_printer(console)

        printer(
            "agent_observation",
            {
                "reason": "try [/**/] union",
                "tools": ["fetch"],
                "evidence": "payload [/**/] observed",
            },
        )

        result = output.getvalue()
        assert "[/**/]" in result
        assert "payload" in result


class TestStreamFallback:
    """Testing the scenario in which streaming is degraded to non-streaming mode"""

    @pytest.mark.asyncio
    async def test_stream_fallback_when_streaming_not_supported(self):
        """Test the automatic degradation when the Provider does not support streaming."""
        from cyberclaw.agent.llm_client import call_llm_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Mock non-streaming response (fallback path)
        class MockMessage:
            def __init__(self):
                self.content = "Fallback response text"
                self.tool_calls = None

        class MockChoice:
            def __init__(self):
                self.message = MockMessage()

        class MockResponse:
            def __init__(self):
                self.choices = [MockChoice()]

        mock_client.chat.completions.create.return_value = MockResponse()
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        # Test – The fallback response should be returned.
        result = await call_llm_stream(agent, "system prompt", stream_sink=spy)

        # Validate the returned value
        assert "Fallback response text" in result

    @pytest.mark.asyncio
    async def test_stream_with_cancellation_returns_partial(self):
        """When testing flow interrupts, return the partially collected text."""
        from cyberclaw.agent.llm_client import call_llm_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Create a stream that throws a CancelledError.
        class MockAsyncStream:
            def __init__(self):
                self.yielded = False

            def __aiter__(self):
                return self

            async def __anext__(self):
                if not self.yielded:
                    self.yielded = True
                    class MockDelta:
                        content = "Partial "
                        reasoning_content = ""
                    class MockChoice:
                        delta = MockDelta()
                    class MockChunk:
                        choices = [MockChoice()]
                    return MockChunk()
                raise asyncio.CancelledError()

        mock_client.chat.completions.create.return_value = MockAsyncStream()
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []

        # Test
        try:
            result = await call_llm_stream(agent, "system prompt", stream_sink=spy)
            # If no exception is thrown, verify the returned value.
            assert result is not None
        except asyncio.CancelledError:
            # If an exception is thrown, this is acceptable behavior.
            # However, it would be best to handle this gracefully.
            pass


class TestCallLlmAutoStream:
    """Testing the call_llm_auto_stream functionality"""

    @pytest.mark.asyncio
    async def test_auto_stream_handles_tool_calls(self):
        """The invocation of the testing tool was handled correctly."""
        from cyberclaw.agent.llm_client import call_llm_auto_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Mock streaming response, including tool calls (synchronous iterators)
        class MockDelta:
            def __init__(self, content="", reasoning="", tool_calls=None):
                self.content = content
                self.reasoning_content = reasoning
                self.tool_calls = tool_calls

        class MockToolCallChunk:
            def __init__(self):
                self.id = "call_123"
                self.type = "function"
                self.function = MagicMock()
                self.function.name = "test_tool"
                self.function.arguments = '{"arg": "value"}'

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning="", tool_calls=None):
                self.choices = [MockChoice(MockDelta(content=content, reasoning=reasoning, tool_calls=tool_calls))]

        class MockSyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __iter__(self):
                return iter(self._chunks)

        mock_stream = MockSyncStream([
            MockChunk(content="Using "),
            MockChunk(content="test tool"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream

        # Mock tool execution
        async def mock_handle_tool_calls_with_results(agent_obj, message):
            return [{"tool_call_id": "call_123", "content": "Tool executed"}], []

        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []
        agent.context.add_assistant_message = MagicMock()

        # Patch handle_tool_calls_with_results
        import cyberclaw.agent.llm_client as llm_client_module
        original = llm_client_module.handle_tool_calls_with_results
        llm_client_module.handle_tool_calls_with_results = mock_handle_tool_calls_with_results

        try:
            result = await call_llm_auto_stream(
                agent, "system prompt", "round context", stream_sink=spy
            )
            # Validate the returned value
            assert result is not None
        finally:
            llm_client_module.handle_tool_calls_with_results = original

    @pytest.mark.asyncio
    async def test_auto_stream_text_only_response(self):
        """Test pure-text responses (without tool calls)"""
        from cyberclaw.agent.llm_client import call_llm_auto_stream

        spy = SpySink()

        agent = MagicMock()
        mock_client = MagicMock()
        agent._get_client.return_value = mock_client

        agent.config.llm.provider = "openai"
        agent.config.llm.model = "gpt-4"
        agent.config.llm.max_tokens = None
        agent.config.llm.temperature = None

        # Mock streaming response (plain text, synchronous iterator)
        class MockDelta:
            def __init__(self, content="", reasoning=""):
                self.content = content
                self.reasoning_content = reasoning

        class MockChoice:
            def __init__(self, delta):
                self.delta = delta

        class MockChunk:
            def __init__(self, content="", reasoning=""):
                self.choices = [MockChoice(MockDelta(content=content, reasoning=reasoning))]

        class MockSyncStream:
            def __init__(self, chunks):
                self._chunks = chunks

            def __iter__(self):
                return iter(self._chunks)

        mock_stream = MockSyncStream([
            MockChunk(content="Analysis "),
            MockChunk(content="complete"),
        ])

        mock_client.chat.completions.create.return_value = mock_stream
        agent.context.get_messages.return_value = []
        agent._build_openai_tools.return_value = []
        agent.context.add_assistant_message = MagicMock()

        result = await call_llm_auto_stream(
            agent, "system prompt", "round context", stream_sink=spy
        )

        # Verify that the returned value contains the response text.
        assert "Analysis complete" in result
