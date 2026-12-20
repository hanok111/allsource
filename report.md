# 全覆盖清洗源构建报告

生成时间: 2026-12-20 20:59 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 132 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 265 | 899 KB |
| AltGallery | 成功 | 143 | 812 KB |
| Tony | 成功 | 154 | 193 KB |
| Laincat | 成功 | 125 | 729 KB |
| WuXu | 成功 | 37 | 221 KB |
| Accretion | 成功 | 5364 | 6194 KB |
| 小王聚合 | 成功 | 3609 | 2150 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10800 | 11014 KB |

## 清洗统计

- 合并前有效条目总数: **20766**
- 去重后总数: **5395**（去掉重复 15371 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **810** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3495 KB**（3.41 MB）
- 二次去重(清洗后同名): 7419 -> 7111 条（同名合并去掉 308 条；同名不同作者保留组 116 组）
- 名称平均长度: 19.4 -> 12.3 字符
- TikTok 相关条目: 46 -> 21 条
- 远古过滤: 7111 -> 5395 条, 按规则删 {'family_old_variant': 38, 'ancient_static_host': 1634, 'pre2022': 31, 'pre2023': 8, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 45, 'youtube': 44, 'instagram': 31, '微信': 21} -> {'tiktok': 21, 'youtube': 29, 'instagram': 23, '微信': 16}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 472, '2024': 1520, '2025': 772, '2026': 4303} -> {'2022': 5, '2023': 111, '2024': 219, '2025': 759, '2026': 4301}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok MoeMulti | 48.2.0 | 2026-12-18 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
| TikTok DL Cracked | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 48.2.0 | 2026-12-18 |
| TikTok LRD Cracked | 48.2.0 | 2026-12-18 |
| Tiktok LRD Moe | 48.2.0 | 2026-12-18 |
| TikTok Moe ASJ | 48.2.0 | 2026-12-18 |
| TikTok Moe BHTTPP Moe | 48.2.0 | 2026-12-18 |
| TikTok Moe GTok | 48.2.0 | 2026-12-18 |
| TikTok Moe InfiniTok | 48.2.0 | 2026-12-18 |
| TikTok Moe RuskTok | 48.2.0 | 2026-12-18 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok TTKillerPlus | 48.2.0 | 2026-12-18 |
| Tiktok VibeTok Moe | 48.2.0 | 2026-12-18 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok EOS Beta 10 Moe | 43.8.0 | 2026-02-11 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2150 KB（2.10 MB），清洗源为其 163%
- 对比 Accretion 全量原始大小: 6194 KB（6.05 MB），清洗源为其 56%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| BattLab | 1.0 | 2026-12-21T00:00:00Z | ipa.g201.com |
| Getipa | 1.5.7 | 2026-12-20T16:22:45Z | github.com |
| WQ Files | 0.9.80 | 2026-12-20T15:32:46Z | github.com |
| FindDiamonds | 1.2.21 | 2025-10-08T00:00:00Z | github.com |
| thunder | 0.9.0 | 2026-12-02T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
