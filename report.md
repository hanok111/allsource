# 全覆盖清洗源构建报告

生成时间: 2026-12-23 04:29 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 135 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 328 | 1077 KB |
| AltGallery | 成功 | 144 | 812 KB |
| Tony | 成功 | 152 | 193 KB |
| Laincat | 成功 | 125 | 732 KB |
| WuXu | 成功 | 37 | 222 KB |
| Accretion | 成功 | 5192 | 6030 KB |
| 小王聚合 | 成功 | 3599 | 2141 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10860 | 11080 KB |

## 清洗统计

- 合并前有效条目总数: **20706**
- 去重后总数: **5298**（去掉重复 15408 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **807** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3442 KB**（3.36 MB）
- 二次去重(清洗后同名): 7290 -> 7015 条（同名合并去掉 275 条；同名不同作者保留组 117 组）
- 名称平均长度: 19.1 -> 12.1 字符
- TikTok 相关条目: 33 -> 8 条
- 远古过滤: 7015 -> 5298 条, 按规则删 {'family_old_variant': 38, 'pre2022': 31, 'pre2023': 8, 'ancient_static_host': 1635, 'family_stale_nongh': 3, 'version_lag': 2}
- 热门族过滤前后: {'tiktok': 32, 'youtube': 30, 'instagram': 20, '微信': 7} -> {'tiktok': 8, 'youtube': 14, 'instagram': 12, '微信': 2}
- 日期年份分布: {'2015': 1, '2016': 1, '2017': 2, '2018': 3, '2019': 5, '2020': 14, '2021': 5, '2022': 13, '2023': 470, '2024': 1522, '2025': 717, '2026': 4262} -> {'2022': 5, '2023': 110, '2024': 219, '2025': 704, '2026': 4260}

## TikTok 保留清单

| 名称 | 版本 | 日期 |
|---|---|---|
| BHTikTok | 0.0.1 | 2026-12-19 |
| Tiktok AC Moe | 48.2.0 | 2026-12-18 |
| TikTok Moe BHTTPP Moe | 48.2.0 | 2026-12-18 |
| Tiktok SY Moe | 48.2.0 | 2026-12-18 |
| TikTok Moe ASJ | 47.7.0 | 2026-11-11 |
| Tiktok RX | 47.7.0 | 2026-11-11 |
| BHTikTokPlus | 47.5.0 | 2026-10-28 |
| TikTok | 46.6.0 | 2026-08-30 |
- 对比 小王聚合 全量原始大小: 2141 KB（2.09 MB），清洗源为其 161%
- 对比 Accretion 全量原始大小: 6030 KB（5.89 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Local Typeless | 0.1.1 | 2026-12-23T02:41:58Z | github.com |
| XMGO | 0.1.2 | 2026-12-23T02:31:24Z | github.com |
| MIOS Flasher | 1.6.4 | 2026-12-23T02:29:52Z | github.com |
| Avalar | 04.87.01 | 2025-08-30T00:00:00Z | file.ipaomtk.com |
| FocuBili | 1.9.1 | 2026-12-03T00:00:00Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
