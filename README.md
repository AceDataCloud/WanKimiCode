# Wan for Kimi Code

<img src="https://cdn.acedata.cloud/a033884259.png" width="64" height="64" alt="Wan" />

Generate Wan videos with text, frames, or references and retrieve the original task. [简体中文](readme/README_zh_Hans.md)

## Install in Kimi Code

Use Kimi Code CLI 2.8.1 and install [uv](https://docs.astral.sh/uv/getting-started/installation/) so `uvx` is on PATH. Open a reviewed checkout in Kimi and run:

```text
/plugins install /absolute/path/to/WanKimiCode
```

Review and accept Kimi's plugin trust prompt, then run `/reload`. For a source preview from Kimi, use `/plugins install https://github.com/AceDataCloud/WanKimiCode/tree/feat/native-wan-plugin-20261130`. The [candidate marketplace](docs/marketplace-candidate.json) uses the same source branch.

The extension starts the pinned local package `mcp-wan==2026.11.28.0`. Set `ACEDATACLOUD_API_TOKEN` in the environment that starts Kimi, using your raw [application API key](https://platform.acedata.cloud/console/applications). For a restricted key, allow `/wan/videos` and `/wan/tasks` for these operations. Keep your key out of prompts and shared files.

## Find and use the tools

Run `/plugins info wan-by-ace` to inspect the installed plugin and use `/mcp` to check its server. The manifest enables `wan_list_models`, `wan_list_resolutions`, `wan_generate_video`, `wan_generate_video_from_image`, `wan_generate_video_all_in_one`, `wan_get_task`.

Run `/wan-by-ace:check` for the reference tools. Run `/wan-by-ace:status TASK_ID` to retrieve an existing task. Generation and edits can use service credits. Use the Wan 3 all-in-one tool when the selected model accepts typed frames or reference media. Query your original task ID for the result.

[Official Kimi custom plugin guide](https://moonshotai.github.io/kimi-code/en/customization/plugins) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.AceDataCloud%2Fmcp-wan/versions/latest)
