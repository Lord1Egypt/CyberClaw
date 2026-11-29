"""CC-031: concurrent Web work keeps its own language."""

from __future__ import annotations

import asyncio

from cyberclaw.i18n import _, current_lang, init_i18n, language_scope, use_context_language


async def test_concurrent_tasks_keep_their_own_language():
    init_i18n(lang="en")
    seen: dict[str, list[str]] = {"zh": [], "en": []}

    async def render(lang: str):
        use_context_language(lang=lang)
        for _round in range(20):
            seen[lang].append(current_lang())
            await asyncio.sleep(0)

    await asyncio.gather(render("zh"), render("en"), render("zh"))
    assert set(seen["zh"]) == {"zh"}
    assert set(seen["en"]) == {"en"}
    assert current_lang() == "en"  # the global (CLI) language is untouched


def test_language_scope_restores_previous_choice():
    init_i18n(lang="en")
    with language_scope(lang="zh"):
        assert current_lang() == "zh"
        with language_scope(lang="en"):
            assert current_lang() == "en"
        assert current_lang() == "zh"
    assert current_lang() == "en"


def test_missing_key_falls_back_to_key_and_placeholders_work():
    init_i18n(lang="en")
    with language_scope(lang="zh"):
        assert _("no.such.key.for.test") == "no.such.key.for.test"
    assert "{" not in _("cli.target_set", target="t.example")
