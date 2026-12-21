# 全覆盖清洗源构建报告

生成时间: 2026-12-21 14:00 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 133 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 287 | 963 KB |
| AltGallery | 成功 | 145 | 817 KB |
| Tony | 成功 | 154 | 193 KB |
| Laincat | 成功 | 125 | 725 KB |
| WuXu | 成功 | 37 | 221 KB |
| Accretion | 成功 | 5298 | 6145 KB |
| 小王聚合 | 成功 | 3599 | 2141 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10825 | 11045 KB |

## 清洗统计

- 合并前有效条目总数: **20739**
- 去重后总数: **5352**（去掉重复 15387 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **810** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3473 KB**（3.39 MB）
- 二次去重(清洗后同名): 7358 -> 7069 条（同名合并去掉 289 条；同名不同作者保留组 119 组）
- 名称平均长度: 19.2 -> 12.2 字符
- TikTok 相关条目: 45 -> 20 条
- 远古过滤: 7069 -> 5352 条, 按规则删 {'family_old_variant': 39, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1634, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 44, 'youtube': 41, 'instagram': 28, '微信': 7} -> {'tiktok': 20, 'youtube': 25, 'instagram': 20, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 473, '2024': 1521, '2025': 738, '2026': 4293} -> {'2022': 5, '2023': 112, '2024': 219, '2025': 725, '2026': 4291}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 48.2.0 | 2026-12-18 |
| TikTok Moe BHTTPP Moe | 48.2.0 | 2026-12-18 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok VibeTok Moe | 48.2.0 | 2026-12-18 |
| TikTok DL Cracked | 47.7.0 | 2026-11-11 |
| TikTok LRD Cracked | 47.7.0 | 2026-11-11 |
| Tiktok LRD Moe | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.7.0 | 2026-11-11 |
| TikTok Moe GTok | 47.7.0 | 2026-11-11 |
| TikTok Moe InfiniTok | 47.7.0 | 2026-11-11 |
| Tiktok MoeMulti | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| TikTok Moe RuskTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok EOS Beta 10 Moe | 43.8.0 | 2026-02-11 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2141 KB（2.09 MB），清洗源为其 162%
- 对比 Accretion 全量原始大小: 6145 KB（6.00 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Provenance Alpha | 3.4.0 | 2026-12-21T11:07:12Z | github.com |
| Oni | 3.9.1 | 2026-12-21T10:43:16Z | github.com |
| MyDouyin | 0.4.9 | 2026-12-21T10:41:26Z | github.com |
| Facebook Messenger 526 pro | 526 | 2025-09-25T00:00:00Z | drive.usercontent.google.com |
| waypoint-lab | 1.0 | 2026-12-01T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
