# 全覆盖清洗源

AltStore / SideStore / LiveContainer 全覆盖清洗源，自动更新。

## 源地址

直链：

```
https://raw.githubusercontent.com/hanok111/allsource/main/source.json
```

国内加速：

```
https://gh-proxy.com/https://raw.githubusercontent.com/hanok111/allsource/main/source.json
```

在 LiveContainer / SideStore 的「源」页面点 `+`，粘贴任一地址即可。

## 更新频率

每 6 小时自动重建一次（GitHub Actions），也可手动触发。手机上源地址不变，下拉刷新源即可看到最新条目。

## 上游来源

合并以下公开源：Accretion 全量、小王聚合、AppTesters、Kevin、vaeann、AltGallery、Tony、Laincat、WuXu、CyPwn、driftywinds、uYouEnhanced 等。某个上游临时不可用时自动跳过，不影响整源。

## 去重与清洗规则

- 同一应用只保留一条：优先下载直连原作者 GitHub 的，其次版本号最高，其次日期最新；不同包名的修改版变体都保留。
- 每应用只保留最新一个版本，剥掉截图与长描述瘦身。
- 日期统一格式并按日期倒序；异常日期剔除。
- 标注版本与下载文件名不一致时，以文件名版本为准。

## 提示

条目数较多，LiveContainer 里请用搜索找应用，不要滚动浏览列表；源多了会卡，建议只挂这一个全覆盖源。

本仓库只做索引聚合，不托管、不修改任何 IPA，应用版权归各自作者。
