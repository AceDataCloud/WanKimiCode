import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PluginContract(unittest.TestCase):
    def test_pins_one_stdio_server_with_product_tools(self):
        manifest = json.loads((ROOT / "kimi.plugin.json").read_text())
        self.assertEqual(manifest["name"], 'wan-by-ace')
        self.assertEqual(manifest["version"], '0.1.0')
        self.assertEqual(list(manifest["mcpServers"]), ['wan'])
        server = manifest["mcpServers"]['wan']
        self.assertEqual(server, {'transport': 'stdio', 'command': 'uvx', 'args': ['mcp-wan==2026.11.28.0'], 'enabledTools': ['wan_list_models', 'wan_list_resolutions', 'wan_generate_video', 'wan_generate_video_from_image', 'wan_generate_video_all_in_one', 'wan_get_task']})
        self.assertFalse(any(key in manifest for key in ("hooks", "tools", "configFile")))
        self.assertTrue((ROOT / manifest["skills"] / 'wan' / "SKILL.md").is_file())
        self.assertTrue((ROOT / manifest["commands"] / "check.md").is_file())

    def test_documents_application_key_and_host_reload(self):
        for path in ("README.md", "readme/README_zh_Hans.md"):
            instructions = (ROOT / path).read_text()
            self.assertIn("/plugins install ", instructions)
            self.assertIn("/reload", instructions)
            self.assertIn("ACEDATACLOUD_API_TOKEN", instructions)

    def test_custom_source_catalog_matches_plugin(self):
        catalog = json.loads((ROOT / "docs/marketplace-candidate.json").read_text())
        manifest = json.loads((ROOT / "kimi.plugin.json").read_text())
        self.assertEqual(catalog["version"], "2")
        entry, = catalog["plugins"]
        self.assertEqual((entry["id"], entry["version"]), (manifest["name"], manifest["version"]))
        self.assertEqual(entry["source"], 'https://github.com/AceDataCloud/WanKimiCode/tree/feat/native-wan-plugin-20261130')
        self.assertNotIn("tier", entry)
