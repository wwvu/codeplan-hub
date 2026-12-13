"""Static deployment and data-copy contracts for the public CodePlan site."""
from __future__ import annotations

import json
import re
import struct
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://wwvu.github.io/codeplan-hub/"
CHATGPT_URL = "https://chatgpt.com/pricing"


class SiteMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.providers = json.loads((ROOT / "data/providers.json").read_text(encoding="utf-8"))
        cls.plans = json.loads((ROOT / "data/plans.json").read_text(encoding="utf-8"))

    def test_canonical_open_graph_and_json_ld_use_public_project_url(self) -> None:
        canonical = re.search(r'<link rel="canonical" href="([^"]+)"', self.html)
        og_url = re.search(r'<meta property="og:url" content="([^"]+)"', self.html)
        json_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(canonical)
        self.assertIsNotNone(og_url)
        self.assertIsNotNone(json_ld)
        self.assertEqual(canonical.group(1), SITE_URL)
        self.assertEqual(og_url.group(1), SITE_URL)
        self.assertEqual(json.loads(json_ld.group(1))["url"], SITE_URL)
        self.assertNotIn("codeplan.example.com", self.html)

    def test_social_image_url_and_artifact_are_valid(self) -> None:
        expected = SITE_URL + "og-image.png"
        og_image = re.search(r'<meta property="og:image" content="([^"]+)"', self.html)
        twitter_image = re.search(r'<meta name="twitter:image" content="([^"]+)"', self.html)
        self.assertIsNotNone(og_image)
        self.assertIsNotNone(twitter_image)
        self.assertEqual(og_image.group(1), expected)
        self.assertEqual(twitter_image.group(1), expected)
        image = (ROOT / "og-image.png").read_bytes()
        self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", image[16:24]), (1200, 630))

    def test_sitemap_and_robots_use_the_public_project_url(self) -> None:
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        root = ET.parse(ROOT / "sitemap.xml").getroot()
        self.assertEqual([node.text for node in root.findall(".//sm:loc", ns)], [SITE_URL])
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {SITE_URL}sitemap.xml", robots)
        self.assertNotIn("codeplan.example.com", robots)

    def test_filter_selects_have_visible_associated_labels(self) -> None:
        self.assertRegex(self.html, r'<label class="fb-label" for="fPlatform">平台</label>')
        self.assertRegex(self.html, r'<label class="fb-label" for="fModels">模型</label>')

    def test_detail_heading_is_programmatically_focusable(self) -> None:
        self.assertRegex(self.html, r'<h2 id="detailTitle" tabindex="-1">套餐对比</h2>')

    def test_keyboard_card_selection_moves_focus_to_results(self) -> None:
        self.assertIn("selectCard(card.dataset.id, true)", self.html)
        self.assertIn("focusTarget.focus({ preventScroll: true })", self.html)

    def test_load_error_cannot_be_overwritten_by_search(self) -> None:
        self.assertIn("if (dataLoadError) return;", self.html)
        self.assertIn("dataLoadError = true;", self.html)
        self.assertIn("search.disabled = true", self.html)

    def test_freshness_label_is_latest_and_rows_show_their_own_dates(self) -> None:
        dates = {p["asOf"] for p in self.plans if p.get("asOf")}
        self.assertGreater(len(dates), 1)
        self.assertIn("最新核验", self.html)
        self.assertIn("plan.asOf", self.html)
        self.assertNotIn("数据截至 ", self.html)

    def test_brand_returns_to_project_site_not_origin_root(self) -> None:
        brand = re.search(r'<a class="brand" href="([^"]+)"', self.html)
        self.assertIsNotNone(brand)
        self.assertEqual(brand.group(1), "./")


class ProviderPlanConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.providers = {p["id"]: p for p in json.loads((ROOT / "data/providers.json").read_text(encoding="utf-8"))}
        cls.plans = json.loads((ROOT / "data/plans.json").read_text(encoding="utf-8"))
        cls.by_provider = {}
        for plan in cls.plans:
            cls.by_provider.setdefault(plan["providerId"], []).append(plan)

    def test_all_provider_card_urls_are_real_https_links(self) -> None:
        missing = [p["id"] for p in self.providers.values() if not (p.get("url") or "").startswith("https://")]
        self.assertEqual(missing, [])

    def test_all_chatgpt_entry_points_are_official(self) -> None:
        for provider in self.providers.values():
            if provider["name"] == "ChatGPT":
                self.assertEqual(provider["url"], CHATGPT_URL)
        for plan in self.plans:
            if plan["provider"] == "ChatGPT":
                self.assertEqual(plan["subscribeUrl"], CHATGPT_URL)
        coding_names = {p["planName"] for p in self.by_provider["coding-chatgpt"]}
        self.assertEqual(coding_names, {"Plus", "Business"})

    def test_token_chatgpt_review_matches_listed_usd_price(self) -> None:
        provider = self.providers["token-chatgpt"]
        plan = self.by_provider["token-chatgpt"][0]
        self.assertEqual((plan["price"], plan["currency"]), (100, "USD"))
        self.assertIn("$100", provider["review"])
        self.assertNotIn("¥28.8", provider["review"])

    def test_plan_count_copy_matches_rows_for_incomplete_token_lists(self) -> None:
        aliyun = self.providers["token-aliyun"]
        alaya = self.providers["token-alaya"]
        tencent = self.providers["token-tencent"]
        self.assertEqual(len(self.by_provider["token-aliyun"]), 3)
        self.assertIn("3 档", aliyun["blurb"])
        self.assertNotIn("7档", aliyun["blurb"])
        self.assertEqual(len(self.by_provider["token-alaya"]), 1)
        self.assertIn("1 档", alaya["blurb"])
        self.assertNotIn("三档", alaya["blurb"])
        self.assertEqual(len(self.by_provider["token-tencent"]), 4)
        self.assertIn("四档", tencent["review"])
        self.assertNotIn("8 档", tencent["review"])
        self.assertNotIn("¥28", tencent["review"])

    def test_provider_references_and_ids_are_consistent(self) -> None:
        provider_ids = set(self.providers)
        plan_ids = [p["id"] for p in self.plans]
        self.assertEqual(len(plan_ids), len(set(plan_ids)))
        self.assertTrue(all(p["providerId"] in provider_ids for p in self.plans))
        self.assertEqual((len(self.providers), len(self.plans)), (59, 127))


if __name__ == "__main__":
    unittest.main()
