# 全覆盖清洗源构建报告

生成时间: 2026-12-22 22:41 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 135 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 306 | 1019 KB |
| AltGallery | 成功 | 144 | 811 KB |
| Tony | 成功 | 152 | 193 KB |
| Laincat | 成功 | 125 | 729 KB |
| WuXu | 成功 | 37 | 222 KB |
| Accretion | 成功 | 5350 | 6194 KB |
| 小王聚合 | 成功 | 3600 | 2141 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10855 | 11075 KB |

## 清洗统计

- 合并前有效条目总数: **20838**
- 去重后总数: **5405**（去掉重复 15433 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **810** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3503 KB**（3.42 MB）
- 二次去重(清洗后同名): 7423 -> 7116 条（同名合并去掉 307 条；同名不同作者保留组 113 组）
- 名称平均长度: 19.2 -> 12.3 字符
- TikTok 相关条目: 46 -> 21 条
- 远古过滤: 7116 -> 5405 条, 按规则删 {'family_old_variant': 36, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1631, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 45, 'youtube': 42, 'instagram': 29, '微信': 7} -> {'tiktok': 21, 'youtube': 28, 'instagram': 22, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 469, '2024': 1516, '2025': 764, '2026': 4323} -> {'2022': 5, '2023': 109, '2024': 219, '2025': 751, '2026': 4321}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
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
| TikTok DL Cracked | 47.7.0 | 2026-11-11 |
| Tiktok MoeMulti | 47.7.0 | 2026-11-11 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok EOS Beta 10 Moe | 43.8.0 | 2026-02-11 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2141 KB（2.09 MB），清洗源为其 164%
- 对比 Accretion 全量原始大小: 6194 KB（6.05 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Caliber | 5.19.1 | 2026-12-23T00:00:00Z | github.com |
| Camera | 1.66 | 2026-12-23T00:00:00Z | github.com |
| Enki | 2.40.20 | 2026-12-23T00:00:00Z | github.com |
| IPSW Go | 1.4.7 | 2025-10-17T00:00:00Z | drive.usercontent.google.com |
| Kant | 0.7.4 | 2026-12-04T16:53:37Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
