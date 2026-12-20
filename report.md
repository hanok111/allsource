# 全覆盖清洗源构建报告

生成时间: 2026-12-20 10:11 UTC

## 上游源拉取结果

| 源 | 状态 | 有效条目 | 原始大小 |
|---|---|---:|---:|
| Kevin | 成功 | 54 | 131 KB |
| Qn_ | 失败: 404 Client Error: Not Found for url: https://qnblackcat.github.io/AltStore/apps.json | 0 | 0 KB |
| driftywinds | 成功 | 4 | 13 KB |
| uYouEnhanced | 成功 | 1 | 11 KB |
| vaeann | 成功 | 265 | 896 KB |
| AltGallery | 成功 | 143 | 803 KB |
| Tony | 成功 | 154 | 193 KB |
| Laincat | 成功 | 123 | 713 KB |
| WuXu | 成功 | 37 | 221 KB |
| Accretion | 成功 | 5124 | 5951 KB |
| 小王聚合 | 成功 | 3594 | 2137 KB |
| CyPwn | 成功 | 210 | 243 KB |
| AppTesters | 成功 | 10795 | 11009 KB |

## 清洗统计

- 合并前有效条目总数: **20504**
- 去重后总数: **7670**（去掉重复 12834 条）
- 异常日期置空: **1** 处（处理全量条目时计数）
- 无日期排最后: **0** 个
- 版本按文件名修正: **807** 处
- 无下载链接丢弃: **0** 条
- 最终文件大小: **3421 KB**（3.34 MB）
- 对比 小王聚合 全量原始大小: 2137 KB（2.09 MB），清洗源为其 160%
- 对比 Accretion 全量原始大小: 5951 KB（5.81 MB），清洗源为其 57%

## 抽查 5 个应用

| 名称 | 版本 | 日期 | 下载主机 |
|---|---|---|---|
| Provenance Alpha | 3.4.0 | 2026-12-20T06:18:52Z | github.com |
| AltBridge | 1.3.15 | 2026-12-20T05:18:06Z | github.com |
| XeniOS | 2.4.3 | 2026-12-20T04:11:11Z | github.com |
| VisualMind | 1.11.0 | 2026-11-19T00:00:00Z | fastsign.dev |
| ChopPad | 0.37.2 | 2026-11-13T12:17:51Z | github.com |

## 验证

- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过
- 随机抽查 20 条 downloadURL 非空：通过
