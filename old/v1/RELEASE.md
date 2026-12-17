# v1（no-pit-deepseek 首版，2026-12-11）
- 內容：contract_v1（verbatim／check-before-act／JSON-only／no-markdown）＋tool_v1（一次一調）。
- 注入：maya/apply_v1_maya.py（anchor：effort 行＋render_tools 接合處），check 4 項＋ast。
- 驗證：dry-run 全過；上線後 7 錯重打翻 4（V2-Q022、EXT-026／027／028）。
