"""
SpaceMatch AI · Phase 5 · Unit / Integration tests for the Layout Service
Role: 🧪 QA Engineer

Run:  pytest -v   (needs: pip install fastapi pydantic httpx pytest)

Gate: 主流程通過率 >= 95%. These tests cover prompt building, caching,
the streaming contract, and the area-guard validation.
"""
import sys
from pathlib import Path

import pytest

# make the Phase 4 backend importable
BACKEND = Path(__file__).resolve().parents[2] / "phase4-development" / "backend"
sys.path.insert(0, str(BACKEND))

fastapi = pytest.importorskip("fastapi", reason="requires fastapi installed")
from fastapi.testclient import TestClient  # noqa: E402
import layout_service as svc  # noqa: E402

client = TestClient(svc.app)

ROOM = {"model_id": "room-1", "width_m": 4.0, "length_m": 5.0, "height_m": 2.8}


def _brief(transcript="開放式廚房", **kw):
    return {"transcript": transcript, "room": ROOM, **kw}


def test_build_prompt_includes_area_and_budget():
    req = svc.LayoutRequest(transcript="開放式廚房", room=svc.RoomModel(**ROOM), budget_twd=280000)
    p = svc.build_prompt(req)
    assert "20.0㎡" in p            # 4 * 5
    assert "NT$280,000" in p
    assert "開放式廚房" in p


def test_cache_key_is_stable():
    req = svc.LayoutRequest(transcript="a", room=svc.RoomModel(**ROOM))
    assert svc._cache_key(req) == svc._cache_key(req)


def test_healthz_ok():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_layouts_stream_returns_three_and_done():
    svc._LAYOUT_CACHE.clear()
    r = client.post("/layouts", json=_brief(n=3))
    assert r.status_code == 200
    events = [line for line in r.text.splitlines() if line.strip()]
    kinds = [__import__("json").loads(e)["event"] for e in events]
    assert kinds[0] == "skeleton"
    assert kinds.count("layout") == 3
    assert kinds[-1] == "done"


def test_layouts_are_cached_on_second_call():
    svc._LAYOUT_CACHE.clear()
    client.post("/layouts", json=_brief(transcript="北歐風"))
    r2 = client.post("/layouts", json=_brief(transcript="北歐風"))
    first = __import__("json").loads(r2.text.splitlines()[0])
    assert first["event"] == "cached"


def test_absurd_area_is_rejected():
    big = {**ROOM, "width_m": 40.0, "length_m": 40.0}  # 1600㎡ > 500 guard
    r = client.post("/layouts", json={"transcript": "x", "room": big})
    assert r.status_code == 422


def test_empty_transcript_is_rejected_by_validation():
    r = client.post("/layouts", json={"transcript": "", "room": ROOM})
    assert r.status_code == 422
