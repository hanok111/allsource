# 全覆盖清洗源构建报告

生成时间: 2026-12-27 12:32 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 145 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 390 | 1248 KB |
| AltGallery | 成功 | 147 | 874 KB |
| Tony | 成功 | 153 | 191 KB |
| Laincat | 成功 | 125 | 739 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5221 | 6071 KB |
| 小王聚合 | 成功 | 3633 | 2163 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10901 | 11121 KB |

## 清洗统计

- 合并前有效条目总数: **20877**
- 去重后总数: **5375**（去掉重复 15502 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **800** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3483 KB**（3.40 MB）
- 二次去重(清洗后同名): 7380 -> 7086 条（同名合并去掉 294 条；同名不同作者保留组 114 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 40 -> 15 条
- 远古过滤: 7086 -> 5375 条, 按规则删 {'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1632, 'family_old_variant': 35, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 39, 'youtube': 36, 'instagram': 21, '微信': 7} -> {'tiktok': 15, 'youtube': 21, 'instagram': 14, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 462, '2024': 1511, '2025': 724, '2026': 4345} -> {'2022': 5, '2023': 102, '2024': 214, '2025': 711, '2026': 4343}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok AC Moe | 48.3.0 | 2026-12-22 |
| Tiktok LRD Moe | 48.3.0 | 2026-12-22 |
| TikTok Moe ASJ | 48.3.0 | 2026-12-22 |
| TikTok Moe GTok | 48.3.0 | 2026-12-22 |
| Tiktok MoeMulti | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok EOS B10 Cracked | 48.2.0 | 2026-12-18 |
| TikTok LRD Cracked | 48.2.0 | 2026-12-18 |
| Tiktok TTKillerPlus | 48.2.0 | 2026-12-18 |
| Tiktok VibeTok Moe | 48.2.0 | 2026-12-18 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok EOS Beta 10 Moe | 43.8.0 | 2026-02-11 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2163 KB（2.11 MB），清洗源为其 161%
- 对比 Accretion 全量原始大小: 6071 KB（5.93 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| LiveContainer | 3.8.17 | 2026-12-27T09:31:48Z | github.com |
| BiliSail | 1.3.4 | 2026-12-27T07:27:33Z | github.com |
| Accretion | 1.0.48 | 2026-12-27T06:30:02Z | bbcjpinhvlxocjxlyplt.supabase.co |
| PerfectAIPublic | 1.1.8 | 2025-10-24T00:00:00Z | github.com |
| zve10-studio-releases | 0.1.41 | 2026-12-13T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
