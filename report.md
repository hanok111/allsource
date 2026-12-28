# 全覆盖清洗源构建报告

生成时间: 2026-12-28 04:22 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 55 | 146 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 405 | 1280 KB |
| AltGallery | 成功 | 147 | 869 KB |
| Tony | 成功 | 153 | 191 KB |
| Laincat | 成功 | 125 | 738 KB |
| WuXu | 成功 | 37 | 224 KB |
| Accretion | 成功 | 5154 | 6006 KB |
| 小王聚合 | 成功 | 3629 | 2158 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10907 | 11127 KB |

## 清洗统计

- 合并前有效条目总数: **20827**
- 去重后总数: **5310**（去掉重复 15517 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **799** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3442 KB**（3.36 MB）
- 二次去重(清洗后同名): 7294 -> 7026 条（同名合并去掉 268 条；同名不同作者保留组 116 组）
- 名称平均长度: 19.0 -> 12.0 字符
- TikTok 相关条目: 32 -> 7 条
- 远古过滤: 7026 -> 5310 条, 按规则删 {'family_old_variant': 37, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1635, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 31, 'youtube': 29, 'instagram': 21, '微信': 7} -> {'tiktok': 7, 'youtube': 13, 'instagram': 13, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 461, '2024': 1514, '2025': 698, '2026': 4309} -> {'2022': 5, '2023': 101, '2024': 212, '2025': 685, '2026': 4307}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok RX | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| Tiktok TTKillerPlus | 48.2.0 | 2026-12-18 |
| TikTok LRD Cracked | 47.7.0 | 2026-11-11 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2158 KB（2.11 MB），清洗源为其 160%
- 对比 Accretion 全量原始大小: 6006 KB（5.86 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| RoyM 音乐 | 2.4.0 | 2026-12-28T02:37:38Z | github.com |
| iCube | 1.0.0 | 2026-12-28T02:19:38Z | github.com |
| Mornye | 5.6.1 | 2026-12-28T02:13:55Z | github.com |
| WallpapersCentral | 2.0.6 | 2025-09-26T00:00:00Z | github.com |
| NextStore | 1.0 | 2026-12-12T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
