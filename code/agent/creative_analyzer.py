from __future__ import annotations
import json
import os
import urllib.request


def llm_creative_analysis(ad: dict | None, segments: list[dict]) -> dict | None:
    api_url = os.getenv("LLM_API_URL")
    api_key = os.getenv("LLM_API_KEY")
    model = os.getenv("LLM_MODEL")
    if not api_url or not api_key or not model or ad is None:
        return None
    prompt = {
        "ad_id": ad["ad_id"],
        "ad_copy": ad.get("ad_copy"),
        "cta": ad.get("cta"),
        "media_path": ad.get("media_path"),
        "segment_metrics": segments,
    }
    payload = json.dumps({
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": (
                    "Use only the supplied creative evidence. "
                    "Return concise JSON with element, proposed_change, and reference. "
                    + json.dumps(prompt, ensure_ascii=False)
                ),
            }
        ],
    }).encode("utf-8")
    request = urllib.request.Request(
        api_url,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))
        content = result["choices"][0]["message"]["content"]
        parsed = json.loads(content)
        if not isinstance(parsed, dict):
            return None
        return {
            "ad_variant_id": ad["ad_id"],
            "element": str(parsed.get("element") or "creative"),
            "proposed_change": str(parsed.get("proposed_change") or ""),
            "reference": parsed.get("reference"),
        }
    except Exception:
        return None


def analyze_ad(ad: dict | None, segments: list[dict]) -> dict | None:
    if not ad:
        return None
    llm_result = llm_creative_analysis(ad, segments)
    if llm_result:
        return llm_result
    media_path = str(ad.get("media_path") or "")
    if media_path.lower().endswith(".mp4"):
        element = "video opening"
        if segments:
            segment = min(segments, key=lambda s: abs(s["segment_end_ms"] - s["segment_start_ms"]))
            start_ms = segment["segment_start_ms"]
            end_ms = segment["segment_end_ms"]
            start = f"{start_ms // 60000:02d}:{start_ms // 1000 % 60:02d}"
            end = f"{end_ms // 60000:02d}:{end_ms // 1000 % 60:02d}"
            reference = f"{start}-{end}"
            proposed = "Test the strongest-performing video scene as the opening while holding copy, CTA, offer, audience and placement fixed."
        else:
            reference = media_path
            proposed = "Review the supplied video opening and test a clearer product or offer opening without changing the CTA."
    elif media_path:
        element = "image"
        reference = media_path
        proposed = "Keep the supplied image detail and CTA visible for the funded placement."
    else:
        element = "copy or CTA"
        reference = ad.get("cta") or None
        proposed = f"Keep the existing CTA and supplied copy; test a clear, evidence-specific rewrite only if requested."
    return {"ad_variant_id": ad["ad_id"], "element": element, "proposed_change": proposed, "reference": reference}
