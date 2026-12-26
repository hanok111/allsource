# 全覆盖清洗源构建报告

生成时间: 2026-12-26 12:18 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 142 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 376 | 1213 KB |
| AltGallery | 成功 | 146 | 866 KB |
| Tony | 成功 | 153 | 191 KB |
| Laincat | 成功 | 125 | 738 KB |
| WuXu | 成功 | 37 | 223 KB |
| Accretion | 成功 | 5209 | 6058 KB |
| 小王聚合 | 成功 | 3620 | 2156 KB |
| CyPwn | 成功 | 209 | 242 KB |
| AppTesters | 成功 | 10893 | 11113 KB |

## 清洗统计

- 合并前有效条目总数: **20828**
- 去重后总数: **5365**（去掉重复 15463 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **803** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3482 KB**（3.40 MB）
- 二次去重(清洗后同名): 7360 -> 7081 条（同名合并去掉 279 条；同名不同作者保留组 117 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 38 -> 13 条
- 远古过滤: 7081 -> 5365 条, 按规则删 {'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1636, 'family_old_variant': 36, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 37, 'youtube': 31, 'instagram': 20, '微信': 7} -> {'tiktok': 13, 'youtube': 15, 'instagram': 12, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 468, '2024': 1519, '2025': 716, '2026': 4334} -> {'2022': 5, '2023': 108, '2024': 217, '2025': 703, '2026': 4332}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| TikTok DL Cracked | 47.7.0 | 2026-11-11 |
| Tiktok MoeMulti | 47.7.0 | 2026-11-11 |
| TikTok Moe ASJ | 47.6.0 | 2026-11-06 |
| Tiktok EOS B10 Cracked | 47.6.0 | 2026-11-03 |
| Tiktok LRD Moe | 47.6.0 | 2026-11-03 |
| TikTok Moe RuskTok | 47.6.0 | 2026-11-03 |
| Tiktok TTKillerPlus | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
| Tiktok RX Last Tiktok Version with Comment Flags Working | 41.3.0 | 2025-11-30 |
- 对比 小王聚合 全量原始大小: 2156 KB（2.11 MB），清洗源为其 162%
- 对比 Accretion 全量原始大小: 6058 KB（5.92 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| MyDouyin | 0.4.19 | 2026-12-26T11:56:04Z | github.com |
| Hackers | 5.7.0 | 2026-12-26T10:48:13Z | github.com |
| Kazumi-Swift | 3.2.2 | 2026-12-26T10:47:22Z | github.com |
| Zombie Blast | 3.4.19 | 2025-10-16T00:00:00Z | file.ipaomtk.com |
| iReloc | 1.1.0 | 2026-12-10T12:20:10Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
