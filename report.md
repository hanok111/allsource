# 全覆盖清洗源构建报告

生成时间: 2026-12-28 15:24 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 146 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 404 | 1279 KB |
| AltGallery | 成功 | 148 | 784 KB |
| Tony | 成功 | 153 | 191 KB |
| Laincat | 成功 | 125 | 732 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5082 | 6021 KB |
| 小王聚合 | 成功 | 3629 | 2158 KB |
| CyPwn | 成功 | 209 | 242 KB |
| AppTesters | 成功 | 10912 | 11133 KB |

## 清洗统计

- 合并前有效条目总数: **20759**
- 去重后总数: **5042**（去掉重复 15717 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **785** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3285 KB**（3.21 MB）
- 二次去重(清洗后同名): 7018 -> 6758 条（同名合并去掉 260 条；同名不同作者保留组 98 组）
- 名称平均长度: 19.3 -> 12.1 字符
- TikTok 相关条目: 36 -> 11 条
- 远古过滤: 6758 -> 5042 条, 按规则删 {'pre2022': 29, 'pre2023': 8, 'ancient_static_host': 1640, 'family_old_variant': 34, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 35, 'youtube': 32, 'instagram': 22, '微信': 7} -> {'tiktok': 11, 'youtube': 16, 'instagram': 14, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 4, '2020': 13, '2021': 5, '2022': 13, '2023': 459, '2024': 1519, '2025': 705, '2026': 4033} -> {'2022': 5, '2023': 101, '2024': 213, '2025': 692, '2026': 4031}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| Tiktok MoeMulti | 48.3.0 | 2026-12-22 |
| Tiktok SY Moe | 48.3.0 | 2026-12-22 |
| Tiktok VibeTok Moe | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
| Tiktok EOS B10 Cracked | 47.7.0 | 2026-11-11 |
| TikTok Moe InfiniTok | 47.7.0 | 2026-11-11 |
| Tiktok LRD Moe | 47.6.0 | 2026-11-03 |
| TikTok Moe GTok | 47.6.0 | 2026-11-03 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2158 KB（2.11 MB），清洗源为其 152%
- 对比 Accretion 全量原始大小: 6021 KB（5.88 MB），清洗源为其 55%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Polaris | 0.5.3 | 2026-12-28T13:45:46Z | github.com |
| Kazumi | 2.5.2 | 2026-12-28T12:51:57Z | github.com |
| CarWithin | 1.4.0 | 2026-12-28T12:45:02Z | github.com |
| Shapr3D | 26.230.0 | 2026-12-13T00:00:00Z | github.com |
| Deus Myth | 1.0.3 | 2025-06-18T00:00:00Z | file.ipaomtk.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
