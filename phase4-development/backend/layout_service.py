"""
SpaceMatch AI · Phase 4 · Layout Generation Service
----------------------------------------------------
FastAPI micro-service that turns a voice/text brief + a scanned room model
into 3 candidate layouts, streamed back so the client hits the "15 秒" feel
(skeleton first, images filled in progressively).

Run:  uvicorn layout_service:app --reload
Role: 🧠 AI/ML Engineer
"""
from __future__ import annotations

import asyncio
import json
import time
from typing import AsyncIterator

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

app = FastAPI(title="SpaceMatch Layout Service", version="0.1.0")

# --- naive in-memory cache so repeated briefs return instantly (PoC策略: 快取) ---
_LAYOUT_CACHE: dict[str, list[dict]] = {}


class RoomModel(BaseModel):
    """1:1 model produced by the AR scan step."""
    model_id: str
    width_m: float = Field(gt=0)
    length_m: float = Field(gt=0)
    height_m: float = Field(gt=0, default=2.8)


class LayoutRequest(BaseModel):
    transcript: str = Field(min_length=1, description="使用者語音/文字需求")
    room: RoomModel
    budget_twd: int | None = Field(default=None, ge=0)
    n: int = Field(default=3, ge=1, le=5)


def _cache_key(req: LayoutRequest) -> str:
    return f"{req.room.model_id}:{req.transcript.strip()}:{req.budget_twd}:{req.n}"


def build_prompt(req: LayoutRequest) -> str:
    """Assemble the multimodal prompt (kept transparent for review)."""
    area = round(req.room.width_m * req.room.length_m, 1)
    budget = f"預算 NT${req.budget_twd:,}" if req.budget_twd else "預算未定"
    return (
        f"房型 {req.room.width_m}x{req.room.length_m}m (~{area}㎡), "
        f"淨高 {req.room.height_m}m。{budget}。需求：{req.transcript}. "
        f"請產出 {req.n} 版風格差異化的佈局提案。"
    )


async def _generate_candidate(prompt: str, idx: int) -> dict:
    """
    Placeholder for the real LLM/diffusion call. Simulated latency here;
    in production this awaits the GPU inference endpoint.
    """
    await asyncio.sleep(0.4)  # stand-in for model latency
    styles = ["侘寂 60% + 極簡 30%", "北歐現代", "工業風 + 綠植"]
    return {
        "id": f"layout-{idx}",
        "style": styles[idx % len(styles)],
        "summary": f"提案 {idx + 1}：{prompt[:40]}…",
        "preview_url": f"https://cdn.spacematch.ai/preview/{idx}.png",
    }


async def stream_layouts(req: LayoutRequest) -> AsyncIterator[bytes]:
    """
    Progressive streaming: emit a skeleton immediately, then each candidate
    as it finishes — this is what keeps perceived latency under the 15s red line.
    """
    started = time.perf_counter()
    key = _cache_key(req)

    if key in _LAYOUT_CACHE:
        yield json.dumps({"event": "cached", "layouts": _LAYOUT_CACHE[key]}).encode() + b"\n"
        return

    # 1) skeleton frame so UI can render placeholders right away
    yield json.dumps({"event": "skeleton", "count": req.n}).encode() + b"\n"

    prompt = build_prompt(req)
    results: list[dict] = []
    for i in range(req.n):
        candidate = await _generate_candidate(prompt, i)
        results.append(candidate)
        yield json.dumps({"event": "layout", "index": i, "layout": candidate}).encode() + b"\n"

    _LAYOUT_CACHE[key] = results
    elapsed = round(time.perf_counter() - started, 2)
    yield json.dumps({"event": "done", "elapsed_s": elapsed}).encode() + b"\n"


@app.post("/layouts")
async def generate_layouts(req: LayoutRequest) -> StreamingResponse:
    if req.room.width_m * req.room.length_m > 500:
        raise HTTPException(status_code=422, detail="房間面積異常，請重新掃描")
    return StreamingResponse(stream_layouts(req), media_type="application/x-ndjson")


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "cached_briefs": len(_LAYOUT_CACHE)}
