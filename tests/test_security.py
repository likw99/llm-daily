from llm_daily.collectors.producthunt_collector import ProductHuntCollector
from llm_daily.publishers.render import to_html


def test_producthunt_does_not_print_token_fragments(capsys, tmp_path):
    ProductHuntCollector(api_token="abcd-middle-wxyz", cache_dir=str(tmp_path))
    captured = capsys.readouterr()
    for fragment in ("abcd", "wxyz"):
        assert fragment not in captured.out + captured.err


def test_render_preserves_sources_and_strips_active_content():
    html = to_html('[source](https://example.org)\n\n<script>bad()</script>\n'
                   '<a href="javascript:bad()" onclick="bad()">link</a>')
    assert 'href="https://example.org"' in html
    assert "bad()" not in html
    assert "onclick" not in html
    assert "<script" not in html
