# 全覆盖清洗源构建报告

生成时间: 2026-12-25 22:23 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 141 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 362 | 1172 KB |
| AltGallery | 成功 | 146 | 847 KB |
| Tony | 成功 | 153 | 192 KB |
| Laincat | 成功 | 125 | 733 KB |
| WuXu | 成功 | 37 | 223 KB |
| Accretion | 成功 | 5199 | 6048 KB |
| 小王聚合 | 成功 | 3612 | 2151 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10887 | 11107 KB |

## 清洗统计

- 合并前有效条目总数: **20791**
- 去重后总数: **5344**（去掉重复 15447 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **801** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3468 KB**（3.39 MB）
- 二次去重(清洗后同名): 7332 -> 7061 条（同名合并去掉 271 条；同名不同作者保留组 120 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 36 -> 11 条
- 远古过滤: 7061 -> 5344 条, 按规则删 {'family_old_variant': 37, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1636, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 35, 'youtube': 31, 'instagram': 20, '微信': 7} -> {'tiktok': 11, 'youtube': 15, 'instagram': 12, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 469, '2024': 1521, '2025': 714, '2026': 4313} -> {'2022': 5, '2023': 109, '2024': 218, '2025': 701, '2026': 4311}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| TikTok DL Cracked | 47.6.0 | 2026-11-03 |
| Tiktok LRD Moe | 47.6.0 | 2026-11-03 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2151 KB（2.10 MB），清洗源为其 161%
- 对比 Accretion 全量原始大小: 6048 KB（5.91 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| AZCar 零控 | 2.9.1 | 2026-12-25T18:20:04Z | github.com |
| 盒签 | 0.21.6 | 2026-12-25T17:58:56Z | github.com |
| Mirarr | 3.3.7 | 2026-12-25T17:43:26Z | github.com |
| TravelTown | 2.12.1241 | 2025-10-01T00:00:00Z | github.com |
| tech.miidii.MDBlank | 23.3 | 2026-12-08T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
