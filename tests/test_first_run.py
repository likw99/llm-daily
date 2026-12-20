from unittest.mock import Mock

import pytest

from llm_daily import cli
from llm_daily.llm import Completion


@pytest.mark.parametrize("reply,code", [
    (Completion("private-response", "model"), 0),
    (Completion("", "model"), 1),
    (RuntimeError("private-error"), 1),
])
def test_check_provider_exits_before_pipeline(monkeypatch, capsys, reply, code, tmp_path):
    monkeypatch.setattr(cli, "get_project_root", lambda: tmp_path)
    monkeypatch.setenv("LLMDAILY_PUBLISHERS", "buttondown")
    provider = Mock()
    provider.name = "fake"
    provider.complete.side_effect = [reply]
    factory = Mock(return_value=provider)
    monkeypatch.setattr(cli, "get_provider", factory)
    monkeypatch.setattr(cli, "_setup_logging", lambda: pytest.fail("started the pipeline"))
    assert cli.main(["--check-provider", "--provider", "openai", "--model", "demo"]) == code
    factory.assert_called_once_with("openai", "demo")
    provider.complete.assert_called_once()
    output = capsys.readouterr()
    assert "private-" not in output.out + output.err


def test_dry_run_cannot_trigger_live_check():
    with pytest.raises(SystemExit) as error:
        cli.parse_args(["--check-provider", "--dry-run"])
    assert error.value.code == 2


def test_dotenv_language_before_parsing(monkeypatch, tmp_path):
    monkeypatch.setattr(cli, "get_project_root", lambda: tmp_path)
    monkeypatch.delenv("LLMDAILY_LANG", raising=False)
    (tmp_path / ".env").write_text("LLMDAILY_LANG=both\n")
    parse = cli.parse_args

    def inspect(argv):
        assert parse(argv).lang == "both"
        raise SystemExit(0)

    monkeypatch.setattr(cli, "parse_args", inspect)
    with pytest.raises(SystemExit) as result:
        cli.main([])
    assert result.value.code == 0


def test_failed_translation_keeps_only_english_locally(monkeypatch, tmp_path):
    monkeypatch.setattr(cli, "get_project_root", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cli, "translate_to_chinese", Mock(return_value=Mock(links_match=False)))
    assert cli.main(["--dry-run", "--lang", "zh"]) == 1
    assert not list(tmp_path.rglob("*.zh.md"))
    assert len(list((tmp_path / "data/dry-run/archive").rglob("*.md"))) == 1
