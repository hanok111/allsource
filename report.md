# 全覆盖清洗源构建报告

生成时间: 2026-12-22 05:57 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 134 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 306 | 1019 KB |
| AltGallery | 成功 | 145 | 815 KB |
| Tony | 成功 | 152 | 193 KB |
| Laincat | 成功 | 125 | 725 KB |
| WuXu | 成功 | 37 | 221 KB |
| Accretion | 成功 | 5227 | 6072 KB |
| 小王聚合 | 成功 | 3599 | 2140 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10839 | 11059 KB |

## 清洗统计

- 合并前有效条目总数: **20699**
- 去重后总数: **5305**（去掉重复 15394 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **812** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3446 KB**（3.37 MB）
- 二次去重(清洗后同名): 7301 -> 7020 条（同名合并去掉 281 条；同名不同作者保留组 118 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 41 -> 16 条
- 远古过滤: 7020 -> 5305 条, 按规则删 {'family_old_variant': 37, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1634, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 40, 'youtube': 28, 'instagram': 22, '微信': 7} -> {'tiktok': 16, 'youtube': 12, 'instagram': 14, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 473, '2024': 1519, '2025': 720, '2026': 4264} -> {'2022': 5, '2023': 112, '2024': 219, '2025': 707, '2026': 4262}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok DL Cracked | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 48.2.0 | 2026-12-18 |
| TikTok LRD Cracked | 48.2.0 | 2026-12-18 |
| TikTok Moe InfiniTok | 48.2.0 | 2026-12-18 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok LRD Moe | 47.7.0 | 2026-11-11 |
| TikTok Moe RuskTok | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| Tiktok MoeMulti | 47.6.0 | 2026-11-03 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| Tiktok VibeTok Moe | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok DL Moe | 43.9.0 | 2026-02-25 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2140 KB（2.09 MB），清洗源为其 161%
- 对比 Accretion 全量原始大小: 6072 KB（5.93 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| RoyM 音乐 | 1.5.3 | 2026-12-22T02:30:49Z | github.com |
| MoviePilot | 2.1.5 | 2026-12-22T02:16:07Z | github.com |
| Prisim | 1.0.5 | 2026-12-22T02:13:24Z | github.com |
| ESign VN | 1.5.8 | 2025-09-03T12:00:00Z | github.com |
| RepoPocket | 1.2.9 | 2026-12-01T22:00:32Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
