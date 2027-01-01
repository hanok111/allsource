# 全覆盖清洗源构建报告

生成时间: 2027-01-01 14:23 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 147 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 443 | 1368 KB |
| AltGallery | 成功 | 155 | 832 KB |
| Tony | 成功 | 152 | 192 KB |
| Laincat | 成功 | 126 | 767 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 4980 | 6062 KB |
| 小王聚合 | 成功 | 3711 | 2214 KB |
| CyPwn | 成功 | 209 | 242 KB |
| AppTesters | 成功 | 10958 | 11177 KB |

## 清洗统计

- 合并前有效条目总数: **20831**
- 去重后总数: **5139**（去掉重复 15692 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **801** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3375 KB**（3.30 MB）
- 二次去重(清洗后同名): 6973 -> 6734 条（同名合并去掉 239 条；同名不同作者保留组 99 组）
- 名称平均长度: 19.5 -> 12.0 字符
- TikTok 相关条目: 37 -> 13 条
- 远古过滤: 6734 -> 5139 条, 按规则删 {'family_old_variant': 35, 'pre2022': 28, 'pre2023': 8, 'ancient_static_host': 1519, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 36, 'youtube': 26, 'instagram': 21, '微信': 7} -> {'tiktok': 13, 'youtube': 11, 'instagram': 13, '微信': 1}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 4, '2020': 12, '2021': 5, '2022': 15, '2023': 453, '2024': 1396, '2025': 691, '2026': 4092, '2027': 59} -> {'2022': 7, '2023': 94, '2024': 211, '2025': 678, '2026': 4090, '2027': 59}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok TTKillerPlus | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok Moe GTok | 48.2.0 | 2026-12-18 |
| TikTok Moe InfiniTok | 48.2.0 | 2026-12-18 |
| TikTok Moe RuskTok | 48.2.0 | 2026-12-18 |
| Tiktok MoeMulti | 48.2.0 | 2026-12-18 |
| Tiktok VibeTok Moe | 48.2.0 | 2026-12-18 |
| TikTok LRD Cracked | 47.7.0 | 2026-11-11 |
| Tiktok LRD Moe | 47.7.0 | 2026-11-11 |
| Tiktok SY Moe | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.6.0 | 2026-11-06 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2214 KB（2.16 MB），清洗源为其 152%
- 对比 Accretion 全量原始大小: 6062 KB（5.92 MB），清洗源为其 56%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Flux | 0.23.0 | 2027-01-01T13:19:20Z | github.com |
| I.K.E.M.E.N-Go | 1.1 | 2027-01-01T12:48:26Z | github.com |
| SideInstaller | 2.7.5 | 2027-01-01T11:43:39Z | github.com |
| 红旗LINK | 0.0.0.31 | 2026-12-18T00:00:00Z | github.com |
| AIDA64 | 1.61 | 2025-09-06T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
