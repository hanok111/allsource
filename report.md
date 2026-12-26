# 全覆盖清洗源构建报告

生成时间: 2026-12-26 21:18 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 143 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 376 | 1217 KB |
| AltGallery | 成功 | 146 | 863 KB |
| Tony | 成功 | 153 | 191 KB |
| Laincat | 成功 | 125 | 736 KB |
| WuXu | 成功 | 37 | 223 KB |
| Accretion | 成功 | 5362 | 6219 KB |
| 小王聚合 | 成功 | 3616 | 2151 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10897 | 11117 KB |

## 清洗统计

- 合并前有效条目总数: **20982**
- 去重后总数: **5478**（去掉重复 15504 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **804** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3547 KB**（3.46 MB）
- 二次去重(清洗后同名): 7507 -> 7189 条（同名合并去掉 318 条；同名不同作者保留组 115 组）
- 名称平均长度: 19.2 -> 12.2 字符
- TikTok 相关条目: 46 -> 21 条
- 远古过滤: 7189 -> 5478 条, 按规则删 {'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1632, 'family_old_variant': 35, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 45, 'youtube': 42, 'instagram': 29, '微信': 7} -> {'tiktok': 21, 'youtube': 27, 'instagram': 22, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 466, '2024': 1514, '2025': 766, '2026': 4399} -> {'2022': 5, '2023': 106, '2024': 217, '2025': 753, '2026': 4397}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok MoeMulti | 48.3.0 | 2026-12-22 |
| Tiktok AC Moe | 48.3.0 | 2026-12-22 |
| TikTok DL Cracked | 48.3.0 | 2026-12-22 |
| Tiktok EOS B10 Cracked | 48.3.0 | 2026-12-22 |
| TikTok LRD Cracked | 48.3.0 | 2026-12-22 |
| Tiktok LRD Moe | 48.3.0 | 2026-12-22 |
| TikTok Moe ASJ | 48.3.0 | 2026-12-22 |
| TikTok Moe BHTTPP Moe | 48.3.0 | 2026-12-22 |
| TikTok Moe GTok | 48.3.0 | 2026-12-22 |
| TikTok Moe InfiniTok | 48.3.0 | 2026-12-22 |
| TikTok Moe RuskTok | 48.3.0 | 2026-12-22 |
| Tiktok RX | 48.3.0 | 2026-12-22 |
| Tiktok SY Moe | 48.3.0 | 2026-12-22 |
| Tiktok TTKillerPlus | 48.3.0 | 2026-12-22 |
| Tiktok VibeTok Moe | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok EOS Beta 10 Moe | 43.8.0 | 2026-02-11 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2151 KB（2.10 MB），清洗源为其 165%
- 对比 Accretion 全量原始大小: 6219 KB（6.07 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Provenance Alpha | 3.4.0 | 2026-12-26T17:37:28Z | github.com |
| BiliPlus | 0.3.2 | 2026-12-26T13:23:36Z | github.com |
| Sonora | 2.3.0 | 2026-12-26T13:05:26Z | github.com |
| Euforia | 1.2.16 | 2025-11-21T00:00:00Z | github.com |
| Strata 远程 | 5.1.3 | 2026-12-13T10:16:36Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
