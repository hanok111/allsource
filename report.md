# 全覆盖清洗源构建报告

生成时间: 2027-01-01 23:09 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 148 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 443 | 1370 KB |
| AltGallery | 成功 | 155 | 830 KB |
| Tony | 成功 | 152 | 192 KB |
| Laincat | 成功 | 126 | 767 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5051 | 6206 KB |
| 小王聚合 | 成功 | 3720 | 2221 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10960 | 11179 KB |

## 清洗统计

- 合并前有效条目总数: **20914**
- 去重后总数: **5205**（去掉重复 15709 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **804** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3448 KB**（3.37 MB）
- 二次去重(清洗后同名): 7054 -> 6799 条（同名合并去掉 255 条；同名不同作者保留组 97 组）
- 名称平均长度: 19.4 -> 12.0 字符
- TikTok 相关条目: 34 -> 10 条
- 远古过滤: 6799 -> 5205 条, 按规则删 {'pre2022': 28, 'pre2023': 8, 'ancient_static_host': 1519, 'family_old_variant': 34, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 33, 'youtube': 30, 'instagram': 23, '微信': 7} -> {'tiktok': 10, 'youtube': 15, 'instagram': 15, '微信': 1}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 4, '2020': 12, '2021': 5, '2022': 15, '2023': 453, '2024': 1395, '2025': 687, '2026': 4043, '2027': 178} -> {'2022': 7, '2023': 94, '2024': 211, '2025': 674, '2026': 4041, '2027': 178}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok SY Moe | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok Moe BHTTPP Moe | 48.2.0 | 2026-12-18 |
| Tiktok AC Moe | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.7.0 | 2026-11-11 |
| Tiktok RX | 47.7.0 | 2026-11-11 |
| TikTok Moe RuskTok | 47.6.0 | 2026-11-03 |
| Tiktok TTKillerPlus | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2221 KB（2.17 MB），清洗源为其 155%
- 对比 Accretion 全量原始大小: 6206 KB（6.06 MB），清洗源为其 56%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| FitnessAI | 26.3 | 2027-01-02T00:00:00Z | github.com |
| SnapEdit | 6.36 | 2027-01-02T00:00:00Z | github.com |
| YGO Rogue | 0.2.74 | 2027-01-01T20:01:44Z | github.com |
| Video Editor With Music Effect Premium – Video Editor With M | 8.3 | 2026-12-19T00:00:00Z | archive.org |
| Party Project: Merge Makeover | 1.2.2 | 2025-10-22T00:00:00Z | file.ipaomtk.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
