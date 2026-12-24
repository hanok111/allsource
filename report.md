# 全覆盖清洗源构建报告

生成时间: 2026-12-24 13:06 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 138 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 344 | 1117 KB |
| AltGallery | 成功 | 144 | 740 KB |
| Tony | 成功 | 152 | 193 KB |
| Laincat | 成功 | 125 | 736 KB |
| WuXu | 成功 | 37 | 222 KB |
| Accretion | 成功 | 5239 | 6087 KB |
| 小王聚合 | 成功 | 3607 | 2147 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10881 | 11101 KB |

## 清洗统计

- 合并前有效条目总数: **20798**
- 去重后总数: **5361**（去掉重复 15437 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **800** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3478 KB**（3.40 MB）
- 二次去重(清洗后同名): 7355 -> 7077 条（同名合并去掉 278 条；同名不同作者保留组 120 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 40 -> 15 条
- 远古过滤: 7077 -> 5361 条, 按规则删 {'family_old_variant': 37, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1635, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 39, 'youtube': 32, 'instagram': 22, '微信': 7} -> {'tiktok': 15, 'youtube': 16, 'instagram': 15, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 469, '2024': 1521, '2025': 729, '2026': 4314} -> {'2022': 5, '2023': 109, '2024': 219, '2025': 716, '2026': 4312}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok MoeMulti | 48.3.0 | 2026-12-22 |
| Tiktok RX | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok LRD Cracked | 48.2.0 | 2026-12-18 |
| TikTok Moe ASJ | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok AC Moe | 47.7.0 | 2026-11-11 |
| Tiktok EOS B10 Cracked | 47.7.0 | 2026-11-11 |
| TikTok Moe InfiniTok | 47.7.0 | 2026-11-11 |
| Tiktok TTKillerPlus | 47.7.0 | 2026-11-11 |
| TikTok DL Cracked | 47.6.0 | 2026-11-03 |
| Tiktok LRD Moe | 47.6.0 | 2026-11-03 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2147 KB（2.10 MB），清洗源为其 162%
- 对比 Accretion 全量原始大小: 6087 KB（5.94 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Madeira | 0.3.3 | 2026-12-24T11:05:15Z | github.com |
| IPA Watch | 1.3.8 | 2026-12-24T08:59:41Z | github.com |
| TwinDesk | 3.4.1 | 2026-12-24T08:09:47Z | github.com |
| RaidtheDungeon | 1.88.1 | 2025-10-07T00:00:00Z | file.ipaomtk.com |
| strmify | 1.21.0 | 2026-12-07T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
