# 全覆盖清洗源构建报告

生成时间: 2026-12-31 13:48 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 147 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 431 | 1341 KB |
| AltGallery | 成功 | 151 | 800 KB |
| Tony | 成功 | 152 | 190 KB |
| Laincat | 成功 | 125 | 754 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5028 | 6016 KB |
| 小王聚合 | 成功 | 3690 | 2199 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10955 | 11174 KB |

## 清洗统计

- 合并前有效条目总数: **20839**
- 去重后总数: **5038**（去掉重复 15801 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **799** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3292 KB**（3.22 MB）
- 二次去重(清洗后同名): 7001 -> 6759 条（同名合并去掉 242 条；同名不同作者保留组 101 组）
- 名称平均长度: 19.4 -> 12.0 字符
- TikTok 相关条目: 32 -> 7 条
- 远古过滤: 6759 -> 5038 条, 按规则删 {'family_old_variant': 34, 'pre2022': 29, 'pre2023': 8, 'ancient_static_host': 1645, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 31, 'youtube': 24, 'instagram': 16, '微信': 8} -> {'tiktok': 7, 'youtube': 8, 'instagram': 8, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 4, '2020': 13, '2021': 5, '2022': 13, '2023': 452, '2024': 1521, '2025': 677, '2026': 4067} -> {'2022': 5, '2023': 94, '2024': 210, '2025': 664, '2026': 4065}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| TikTok DL Cracked | 48.3.0 | 2026-12-22 |
| Tiktok SY Moe | 48.3.0 | 2026-12-22 |
| Tiktok TTKillerPlus | 48.3.0 | 2026-12-22 |
| BHTikTok | 0.0.1 | 2026-12-19 |
| TikTok Moe RuskTok | 47.7.0 | 2026-11-11 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2199 KB（2.15 MB），清洗源为其 150%
- 对比 Accretion 全量原始大小: 6016 KB（5.88 MB），清洗源为其 55%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Provenance Alpha | 3.4.0 | 2026-12-31T11:59:36Z | github.com |
| Samae | 3.9.1 | 2026-12-31T06:51:02Z | github.com |
| Emberline | 0.6.0 | 2026-12-31T06:47:20Z | github.com |
| Spanani Store | 0.15.0 | 2026-12-16T23:47:58Z | github.com |
| Zombie Fortress | 0.13.2 | 2025-07-19T00:00:00Z | file.ipaomtk.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
