import importlib.util
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "fetch_gtex_cis_eqtl",
    Path(__file__).parents[1] / "scripts" / "fetch_gtex_cis_eqtl.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_query_collects_all_pages(monkeypatch):
    urls = []

    def fake_get_json(url):
        urls.append(url)
        page = int(url.split("page=")[1].split("&")[0])
        return {"data": [{"page": page}], "paging_info": {"numberOfPages": 2}}

    monkeypatch.setattr(MODULE, "get_json", fake_get_json)
    assert MODULE.query("association/singleTissueEqtl", {"datasetId": "gtex_v10"}) == [
        {"page": 0}, {"page": 1}
    ]
    assert len(urls) == 2
