# 全覆盖清洗源构建报告

生成时间: 2026-12-23 22:29 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 136 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 328 | 1072 KB |
| AltGallery | 成功 | 144 | 809 KB |
| Tony | 成功 | 152 | 193 KB |
| Laincat | 成功 | 125 | 736 KB |
| WuXu | 成功 | 37 | 222 KB |
| Accretion | 成功 | 5266 | 6114 KB |
| 小王聚合 | 成功 | 3603 | 2144 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10869 | 11089 KB |

## 清洗统计

- 合并前有效条目总数: **20793**
- 去重后总数: **5361**（去掉重复 15432 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **803** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3477 KB**（3.40 MB）
- 二次去重(清洗后同名): 7363 -> 7076 条（同名合并去掉 287 条；同名不同作者保留组 115 组）
- 名称平均长度: 19.2 -> 12.2 字符
- TikTok 相关条目: 43 -> 18 条
- 远古过滤: 7076 -> 5361 条, 按规则删 {'family_old_variant': 37, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1634, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 42, 'youtube': 38, 'instagram': 27, '微信': 7} -> {'tiktok': 18, 'youtube': 22, 'instagram': 20, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 470, '2024': 1520, '2025': 732, '2026': 4310} -> {'2022': 5, '2023': 110, '2024': 219, '2025': 719, '2026': 4308}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok AC Moe | 48.3.0 | 2026-12-22 |
| TikTok Moe RuskTok | 48.3.0 | 2026-12-22 |
| Tiktok MoeMulti | 48.3.0 | 2026-12-22 |
| Tiktok SY Moe | 48.3.0 | 2026-12-22 |
| Tiktok VibeTok Moe | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok Moe BHTTPP Moe | 48.2.0 | 2026-12-18 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| TikTok DL Cracked | 47.7.0 | 2026-11-11 |
| Tiktok EOS B10 Cracked | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.7.0 | 2026-11-11 |
| TikTok Moe InfiniTok | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| Tiktok LRD Moe | 47.6.0 | 2026-11-03 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2144 KB（2.09 MB），清洗源为其 162%
- 对比 Accretion 全量原始大小: 6114 KB（5.97 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| AriaS | 0.3.7 | 2026-12-23T22:05:00Z | github.com |
| Provenance Alpha | 3.4.0 | 2026-12-23T18:15:45Z | github.com |
| TwinDesk | 3.4.0 | 2026-12-23T14:10:53Z | github.com |
| Stickman War | 1.0.27 | 2025-10-02T00:00:00Z | file.ipaomtk.com |
| PocketPilot | 1.0.0 | 2026-12-05T10:55:56Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
