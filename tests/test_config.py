from pathlib import Path

import pytest

from llm_daily.utils.common import get_project_root, load_sources


def test_project_root_contains_package():
    assert (get_project_root() / "llm_daily").is_dir()


def test_default_sources_file():
    sources = load_sources()
    names = [s["name"] for s in sources["reddit"]["subreddits"]]
    assert "LocalLLaMA" in names
    assert sources["x"]["list_id"] == ""


def test_sources_env_override(tmp_path: Path, monkeypatch):
    custom = tmp_path / "sources.yaml"
    custom.write_text("reddit:\n  subreddits:\n    - {name: singularity, active: true}\n", encoding="utf-8")
    monkeypatch.setenv("LLMDAILY_SOURCES", str(custom))
    assert load_sources()["reddit"]["subreddits"][0]["name"] == "singularity"


def test_reddit_collector_reads_active_subreddits(tmp_path: Path, monkeypatch):
    from llm_daily.collectors.reddit_collector import RedditCollector

    custom = tmp_path / "sources.yaml"
    custom.write_text(
        "reddit:\n  subreddits:\n    - {name: a, active: true}\n    - {name: b, active: false}\n",
        encoding="utf-8",
    )
    collector = RedditCollector.__new__(RedditCollector)
    assert collector._load_subreddits(str(custom)) == ["a"]


def test_x_collector_requires_list_id(monkeypatch):
    from llm_daily.collectors.x_collector import XCollector

    with pytest.raises(ValueError, match="X_LIST_ID"):
        XCollector(bearer_token="test-token")


def test_x_collector_uses_env_list_id(monkeypatch):
    pytest.importorskip("tweepy")
    from llm_daily.collectors.x_collector import XCollector

    monkeypatch.setenv("X_LIST_ID", "12345")
    assert XCollector(bearer_token="test-token").list_id == "12345"


def test_collector_error_returns_no_data():
    from llm_daily.collectors.base_collector import BaseCollector

    class Broken(BaseCollector):
        def collect_data(self, **kwargs):
            raise RuntimeError("network down")

        def format_for_llm(self, data):
            return "unused"

    assert Broken().run() == ("", {})


def test_anonymous_trending_skips_api(monkeypatch, tmp_path):
    from llm_daily.collectors.github_collector import GitHubCollector

    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    collector = GitHubCollector(cache_dir=str(tmp_path))
    repos = [{"owner": "example", "name": "demo"}]
    assert collector._enrich_repositories(repos) is repos


def test_producthunt_errors_do_not_echo_response(monkeypatch, tmp_path, capsys):
    from unittest.mock import Mock
    from llm_daily.collectors.producthunt_collector import ProductHuntCollector

    collector = ProductHuntCollector(api_token="private-marker", cache_dir=str(tmp_path))
    response = Mock()
    response.json.return_value = {"errors": ["private-marker"]}
    monkeypatch.setattr("requests.post", Mock(return_value=response))
    monkeypatch.setattr(collector, "_fallback_to_web_scraping", lambda *_: [])
    assert collector._fetch_recent_posts(1, 2) == []
    response.raise_for_status.assert_called_once()
    assert "private-marker" not in capsys.readouterr().out
