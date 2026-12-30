# 全覆盖清洗源构建报告

生成时间: 2026-12-30 04:39 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 147 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 420 | 1315 KB |
| AltGallery | 成功 | 148 | 782 KB |
| Tony | 成功 | 152 | 190 KB |
| Laincat | 成功 | 125 | 741 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5055 | 6023 KB |
| 小王聚合 | 成功 | 3673 | 2187 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10930 | 11152 KB |

## 清洗统计

- 合并前有效条目总数: **20810**
- 去重后总数: **5071**（去掉重复 15739 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **790** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3303 KB**（3.23 MB）
- 二次去重(清洗后同名): 7040 -> 6791 条（同名合并去掉 249 条；同名不同作者保留组 101 组）
- 名称平均长度: 19.4 -> 12.1 字符
- TikTok 相关条目: 39 -> 14 条
- 远古过滤: 6791 -> 5071 条, 按规则删 {'family_old_variant': 34, 'pre2022': 29, 'pre2023': 8, 'ancient_static_host': 1644, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 38, 'youtube': 28, 'instagram': 23, '微信': 7} -> {'tiktok': 14, 'youtube': 12, 'instagram': 15, '微信': 1}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 4, '2020': 13, '2021': 5, '2022': 13, '2023': 452, '2024': 1521, '2025': 693, '2026': 4083} -> {'2022': 5, '2023': 94, '2024': 210, '2025': 681, '2026': 4081}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok LRD Moe | 48.3.0 | 2026-12-22 |
| TikTok Moe ASJ | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
| TikTok DL Cracked | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok MoeMulti | 41.3.0 | 2026-01-27 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2187 KB（2.14 MB），清洗源为其 151%
- 对比 Accretion 全量原始大小: 6023 KB（5.88 MB），清洗源为其 55%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| 流动性雷达 | 13.2.73 | 2026-12-30T02:52:48Z | github.com |
| FlyEQ | 0.9.25 | 2026-12-30T02:49:24Z | github.com |
| OmniBox | 1.0.0 | 2026-12-30T02:43:09Z | github.com |
| FitnessCoach | 2.13.6 | 2026-12-16T00:00:00Z | github.com |
| OpenCam | 1.1.1 | 2025-08-14T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
