import unittest
from pathlib import Path

from src.campaign_report import ChannelMetric, summarize_channels
from src.listing_qa import validate_catalog_csv
from src.utm_builder import build_utm_url


class TestEcomGrowthAutomator(unittest.TestCase):
    def test_catalog_csv_flags_anomalies(self) -> None:
        csv_path = Path(__file__).resolve().parent.parent / "examples" / "sample_catalog.csv"
        issues = validate_catalog_csv(csv_path)
        skus_with_errors = {i.sku for i in issues if i.severity == "ERROR"}
        self.assertNotIn("SF-001", skus_with_errors)
        self.assertIn("SF-002", skus_with_errors)

    def test_utm_builder_enforces_lowercase_slugs(self) -> None:
        url = build_utm_url("https://shop.example.com/products/badge", "meta", "paid_social", "q4_launch", "video_a")
        self.assertIn("utm_source=meta", url)
        self.assertIn("utm_content=video_a", url)
        with self.assertRaises(ValueError):
            build_utm_url("https://shop.example.com", "Meta Ads", "cpc", "bad")

    def test_campaign_summary_ranking(self) -> None:
        report = summarize_channels(
            [
                ChannelMetric("tiktok", 10000, 200, 6, 100.0, 240.0),
                ChannelMetric("meta", 10000, 300, 15, 200.0, 800.0),
            ]
        )
        self.assertEqual(report[0]["channel"], "meta")
        self.assertEqual(report[0]["roas"], 4.0)


if __name__ == "__main__":
    unittest.main()
