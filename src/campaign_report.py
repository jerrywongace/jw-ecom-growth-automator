"""Channel creative performance summary calculator (CTR, CVR, ROAS)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChannelMetric:
    channel: str
    impressions: int
    clicks: int
    orders: int
    spend_usd: float
    revenue_usd: float


def summarize_channels(metrics: list[ChannelMetric]) -> list[dict[str, object]]:
    summary: list[dict[str, object]] = []
    for m in metrics:
        ctr = (m.clicks / m.impressions) if m.impressions > 0 else 0.0
        cvr = (m.orders / m.clicks) if m.clicks > 0 else 0.0
        roas = (m.revenue_usd / m.spend_usd) if m.spend_usd > 0 else 0.0
        summary.append(
            {
                "channel": m.channel,
                "ctr_pct": round(ctr * 100, 2),
                "cvr_pct": round(cvr * 100, 2),
                "roas": round(roas, 2),
            }
        )
    summary.sort(key=lambda item: float(item["roas"]), reverse=True)
    return summary
