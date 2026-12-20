#!/usr/bin/env python3
"""全覆盖清洗源构建：合并多源、去重、清洗、瘦身，生成 AltStore 格式 source.json。
零 token 可重复运行。不发布、不上传。"""
import json, re, time, random
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlparse, unquote
import requests

OUT_DIR = Path(__file__).resolve().parent
UA = {"User-Agent": "Mozilla/5.0 (allsource-builder)"}
NOW = datetime.now(timezone.utc)

SOURCES = [
    ("Kevin", "https://kb01111.github.io/Sideload-Sources/source.json", None, 1),
    ("Qn_", "https://qnblackcat.github.io/AltStore/apps.json", None, 2),
    ("driftywinds", "https://raw.githubusercontent.com/driftywinds/driftywinds.github.io/master/AltStore/apps.json", None, 3),
    ("uYouEnhanced", "https://raw.githubusercontent.com/arichornlover/arichornlover.github.io/main/apps.json", None, 4),
    ("vaeann", "https://raw.githubusercontent.com/vaeann/AltSource/main/apps-all.json", None, 5),
    ("AltGallery", "https://raw.githubusercontent.com/bebound/AltGallery/refs/heads/master/all-apps.json", None, 6),
    ("Tony", "https://raw.githubusercontent.com/ztoooooo/sidestore/main/source-direct.json",
     "https://gh-proxy.com/https://raw.githubusercontent.com/ztoooooo/sidestore/main/source-ghproxy.json", 7),
    ("Laincat", "https://cnb.cool/laincat/AltStore/-/git/raw/main/apps.json", None, 8),
    ("WuXu", "https://wuxu1.github.io/wuxu-complete.json", None, 9),
    ("Accretion", "https://getaccretion.app/source.json", None, 10),
    ("小王聚合", "https://raw.githubusercontent.com/Bakaflamemaster/ios-source/main/apps.json", None, 11),
    ("CyPwn", "https://ipa.cypwn.xyz/cypwn.json", None, 12),
    ("AppTesters", "https://repository.apptesters.org", None, 13),
]

stats = {"anomaly_dates": 0, "version_fixed": 0, "no_date": 0, "dropped_no_url": 0}


def fetch(url):
    for attempt in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=90)
            r.raise_for_status()
            return r.content
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def parse_date(v):
    if v is None or v == "":
        return None
    dt = None
    if isinstance(v, (int, float)):
        ts = v / 1000 if v > 1e11 else v
        try:
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        except Exception:
            dt = None
    else:
        s = str(v).strip()
        if re.fullmatch(r"\d{10,13}", s):
            return parse_date(int(s))
        s2 = s.replace("Z", "+00:00")
        for fmt in (None, "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                    "%Y/%m/%d %H:%M:%S", "%Y/%m/%d", "%d/%m/%Y", "%m/%d/%Y"):
            try:
                dt = datetime.fromisoformat(s2) if fmt is None else datetime.strptime(s, fmt)
                break
            except Exception:
                continue
    if dt is None:
        stats["anomaly_dates"] += 1
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    if dt < datetime(2010, 1, 1, tzinfo=timezone.utc) or dt > NOW + timedelta(days=2):
        stats["anomaly_dates"] += 1
        return None
    return dt


def version_tuple(v):
    if not v:
        return ()
    return tuple(int(p) for p in re.findall(r"\d+", str(v))[:5])


FILENAME_VER = re.compile(r"(?<![\d.])v?(\d+\.\d+(?:\.\d+){0,3})(?![\d.])", re.I)


def version_from_url(url):
    name = unquote(urlparse(url).path.rsplit("/", 1)[-1])
    if not name.lower().endswith(".ipa"):
        return None
    stem = re.sub(r"20\d{2}[.\-_]\d{1,2}[.\-_]\d{1,2}", "", name[:-4])
    cands = [m.group(1) for m in FILENAME_VER.finditer(stem)
             if not (len(m.group(1).split(".")[0]) == 4 and m.group(1).startswith("20"))]
    return cands[-1] if cands else None


def norm_name(name):
    return re.sub(r"[\s\-_·•\[\]【】()（）]+", "", str(name or "")).lower()


def is_synthetic_bundle(bid):
    if not bid or "." not in bid:
        return True
    b = bid.lower()
    if any(k in b for k in ("baka", "synthetic", "unknown", "placeholder",
                            "qinghai.source", "iospo.", ".source.a")):
        return True
    if re.search(r"\.a\d{3,}$", b):
        return True
    return bool(re.search(r"[0-9a-f]{16,}", b))


PLACEHOLDER_DEV = ("ios资源专区", "iOS资源专区", "unknown developer", "unknown", "未知开发者", "")

def clean_name(name):
    n = str(name or "").strip()
    n = re.sub(r"^\s*[\[【][^\]】]{1,12}[\]】]\s*", "", n)          # [影音] 前缀
    n = re.sub(r"\s*[\(（]\s*20\d{2}[-/.]\d{1,2}[-/.]\d{1,2}\s*[\)）]\s*$", "", n)  # 尾部日期括号
    n = re.sub(r"\s*[\(（]\s*20\d{2}[-/.]\d{1,2}\s*[\)）]\s*$", "", n)
    # 版本段：_32.7.0 / -32.4.0 / 空格32.9.1 / 紧贴中文或字母的 32.9.1 / v1.2.3
    n = re.sub(r"(?<=[\w\u4e00-\u9fff])[-_ ]?v?\d+\.\d+(?:\.\d+){0,3}(?=$|[\s_\-\(（\u4e00-\u9fff])", " ", n, flags=re.I)
    n = re.sub(r"[-_ ]v?\d+\.\d+(?:\.\d+){0,3}(?=$|[\s_\-])", " ", n, flags=re.I)
    n = re.sub(r"(?<=[A-Za-z])\d+-\d+-\d+(?=[\u4e00-\u9fff\s]|$)", " ", n)  # TikTok32-5-0免拔卡
    n = n.replace("_", " ")
    n = re.sub(r"\s*[\(（][^\(\)（）]*\d+\.\d+[^\(\)（）]*[\)）]\s*$", "", n)  # 尾部含版本括号
    n = re.sub(r"[\s\-·•|/]+$", "", n)
    n = re.sub(r"\s+", " ", n).strip(" -_·•")
    # 中英文之间补空格便于阅读：TikTok免拔卡 -> TikTok 免拔卡（仅字母后接中文且中文段>=2字）
    n = re.sub(r"([A-Za-z])([\u4e00-\u9fff]{2,})", r"\1 \2", n)
    return n or str(name or "").strip()


def fmt_size(size):
    if not isinstance(size, (int, float)) or size <= 0:
        return ""
    if size >= 1048576:
        return f"{size/1048576:.0f}MB" if size >= 10485760 else f"{size/1048576:.1f}MB"
    return f"{size/1024:.0f}KB"


def extract_apps(data):
    if isinstance(data, dict):
        for key in ("apps", "Apps", "data", "items"):
            if isinstance(data.get(key), list):
                return data[key]
        return []
    return data if isinstance(data, list) else []


def normalize(app, src_name, src_prio):
    name = (app.get("name") or app.get("title") or "").strip()
    if not name:
        return None
    bid = app.get("bundleIdentifier") or app.get("bundleID") or app.get("bundleId") or ""
    versions = app.get("versions") if isinstance(app.get("versions"), list) else []
    cands = []
    for v in versions:
        if isinstance(v, dict):
            cands.append({
                "version": str(v.get("version") or "").strip(),
                "buildVersion": str(v.get("buildVersion") or "").strip(),
                "date": v.get("date") or v.get("versionDate"),
                "downloadURL": v.get("downloadURL") or v.get("downloadUrl") or v.get("url") or "",
                "size": v.get("size"),
                "minOSVersion": v.get("minOSVersion") or v.get("minOsVersion"),
            })
    if not cands:
        cands.append({
            "version": str(app.get("version") or "").strip(),
            "buildVersion": str(app.get("buildVersion") or "").strip(),
            "date": app.get("versionDate") or app.get("date") or app.get("updatedAt") or app.get("time"),
            "downloadURL": app.get("downloadURL") or app.get("downloadUrl") or app.get("url") or app.get("link") or "",
            "size": app.get("size"),
            "minOSVersion": app.get("minOSVersion"),
        })
    cands = [c for c in cands if str(c["downloadURL"]).startswith("http")]
    if not cands:
        stats["dropped_no_url"] += 1
        return None
    for c in cands:
        c["_dt"] = parse_date(c["date"])
    cands.sort(key=lambda c: (version_tuple(c["version"]),
                              c["_dt"].timestamp() if c["_dt"] else 0), reverse=True)
    v = cands[0]
    fv = version_from_url(v["downloadURL"])
    if fv and v["version"] and version_tuple(fv) != version_tuple(v["version"]):
        v["version"] = fv
        stats["version_fixed"] += 1
    elif fv and not v["version"]:
        v["version"] = fv
    orig_name = name
    name = clean_name(name)[:60]
    dev = str(app.get("developerName") or app.get("developer") or "").strip()
    if dev.lower() in PLACEHOLDER_DEV or "资源专区" in dev:
        dev = src_name
    sub_parts = []
    if v["_dt"]:
        sub_parts.append(v["_dt"].strftime("%Y-%m-%d"))
    sz = fmt_size(v["size"])
    if sz:
        sub_parts.append(sz)
    subtitle = " · ".join(sub_parts)
    if not subtitle:
        old_sub = (app.get("subtitle") or "").strip()
        subtitle = "" if "资源专区" in old_sub else old_sub[:80]
    desc = str(app.get("localizedDescription") or app.get("description")
               or app.get("versionDescription") or "").strip()
    desc = re.sub(r"\s+", " ", desc)[:600]
    shots = app.get("screenshotURLs") or app.get("screenshots") or []
    if isinstance(shots, dict):
        shots = shots.get("iphone") or shots.get("ipad") or []
    shots = [s for s in shots if isinstance(s, str) and s.startswith("http")][:5] \
        if isinstance(shots, list) else []
    out = {
        "name": name,
        "bundleIdentifier": bid if bid else "com.allsource." + (norm_name(name)[:40] or "app"),
        "developerName": dev[:60],
        "iconURL": app.get("iconURL") or app.get("icon") or "",
        "versions": [{
            "version": v["version"] or "1.0",
            **({"buildVersion": v["buildVersion"]} if v["buildVersion"] else {}),
            **({"date": v["_dt"].strftime("%Y-%m-%dT%H:%M:%SZ")} if v["_dt"] else {}),
            "downloadURL": v["downloadURL"],
            **({"size": int(v["size"])} if isinstance(v["size"], (int, float)) and v["size"] > 0 else {}),
            **({"minOSVersion": str(v["minOSVersion"])} if v["minOSVersion"] else {}),
        }],
    }
    if subtitle:
        out["subtitle"] = subtitle
    if desc:
        out["localizedDescription"] = desc
    if shots:
        out["screenshotURLs"] = shots
    tint = str(app.get("tintColor") or "").strip()
    if re.fullmatch(r"#?[0-9a-fA-F]{6}", tint):
        out["tintColor"] = tint if tint.startswith("#") else "#" + tint
    host = urlparse(v["downloadURL"]).netloc.lower()
    out["_meta"] = {
        "src": src_name, "prio": src_prio, "host": host, "dt": v["_dt"],
        "vt": version_tuple(v["version"]),
        "github": host in ("github.com", "objects.githubusercontent.com",
                           "release-assets.githubusercontent.com"),
        "synthetic": is_synthetic_bundle(bid), "norm": norm_name(name),
        "orig_name": orig_name, "dev": dev,
    }
    return out


CATEGORY_RULES = [
    ("社交", ("微信", "qq", "telegram", "whatsapp", "discord", "instagram", "tiktok",
              "抖音", "小红书", "微博", "twitter", "facebook", "snapchat", "line")),
    ("影音", ("youtube", "bilibili", "哔哩", "music", "音乐", "video", "视频", "movie",
              "电影", "spotify", "netflix", "twitch", "player", "播放", "直播", "tv")),
    ("游戏", ("game", "游戏", "minecraft", "roblox", "pokemon", "genshin", "原神",
              "王者", "和平精英", "pubg", "fortnite", "emu", "模拟器")),
    ("工具", ("tool", "工具", "vpn", "proxy", "代理", "browser", "浏览器", "file",
              "文件", "download", "下载", "tweak", "插件", "注入", "定位", "签名")),
    ("阅读", ("book", "阅读", "小说", "漫画", "manga", "reader", "rss", "新闻")),
    ("摄影", ("photo", "camera", "相机", "修图", "p图", "image", "图片", "壁纸")),
    ("购物", ("淘宝", "拼多多", "京东", "shop", "购物", "外卖", "美团", "饿了么")),
    ("金融", ("bank", "银行", "支付", "alipay", "支付宝", "wallet", "钱包", "股票")),
]


def categorize(app):
    text = (app["name"] + " " + app.get("localizedDescription", "")[:120]).lower()
    for cat, words in CATEGORY_RULES:
        if any(w in text for w in words):
            return cat
    if re.search(r"[\u4e00-\u9fff]", app["name"]):
        return "中文应用"
    return "其他"


def score(app):
    m = app["_meta"]
    return (1 if m["github"] else 0, m["vt"],
            m["dt"].timestamp() if m["dt"] else 0, -m["prio"])


def main():
    report, all_apps, raw_sizes = [], [], {}
    for name, url, fallback, prio in SOURCES:
        try:
            raw = fetch(url)
        except Exception as e:
            if not fallback:
                report.append((name, f"失败: {e}", 0, 0)); continue
            try:
                raw = fetch(fallback)
            except Exception as e2:
                report.append((name, f"失败(含备用): {e2}", 0, 0)); continue
        raw_sizes[name] = len(raw)
        try:
            data = json.loads(raw.decode("utf-8", "ignore"))
        except Exception as e:
            report.append((name, f"非JSON/解析失败: {e}; 前120字节={raw[:120]!r}", 0, len(raw)))
            continue
        apps = extract_apps(data)
        if not apps:
            top = list(data.keys())[:8] if isinstance(data, dict) else type(data).__name__
            report.append((name, f"JSON可解析但无apps数组, 顶层={top}", 0, len(raw)))
            continue
        kept = 0
        for a in apps:
            if isinstance(a, dict):
                n = normalize(a, name, prio)
                if n:
                    all_apps.append(n); kept += 1
        report.append((name, "成功", kept, len(raw)))
        print(f"{name}: {kept} 条, {len(raw)/1024:.0f} KB")

    total_before = len(all_apps)
    best = {}
    for app in all_apps:
        m = app["_meta"]
        key = ("namehost", m["norm"], m["host"]) if m["synthetic"] else ("bid", app["bundleIdentifier"].lower())
        if key not in best or score(app) > score(best[key]):
            best[key] = app
    best2 = {}
    for app in best.values():
        m = app["_meta"]
        key = (m["norm"], app["versions"][0]["version"], m["host"])
        if key not in best2 or score(app) > score(best2[key]):
            best2[key] = app
    best3 = {}
    for app in best2.values():
        key = app["bundleIdentifier"].lower()
        if key not in best3 or score(app) > score(best3[key]):
            best3[key] = app
    pre_second = list(best3.values())
    # 二次去重：清洗后同名合并（针对合成ID多版本堆叠）。
    # 保护规则：同名但均为真实bundleId且开发者互不相同（同名不同作者）时不合并，宁可保留。
    def score2(app):
        m = app["_meta"]
        return (m["vt"], m["dt"].timestamp() if m["dt"] else 0,
                1 if m["github"] else 0, -m["prio"])
    groups = {}
    for app in pre_second:
        groups.setdefault(app["_meta"]["norm"], []).append(app)
    deduped, name_merged, name_kept_groups = [], 0, 0
    for norm, grp in groups.items():
        if len(grp) == 1:
            deduped.append(grp[0]); continue
        devs = {g["_meta"]["dev"].lower() for g in grp if g["_meta"]["dev"]}
        all_real = all(not g["_meta"]["synthetic"] for g in grp)
        if all_real and len(devs) > 1:
            deduped.extend(grp); name_kept_groups += 1; continue
        deduped.append(max(grp, key=score2)); name_merged += len(grp) - 1
    stats["pre_second"] = len(pre_second)
    stats["name_merged"] = name_merged
    stats["name_kept_groups"] = name_kept_groups
    tk_before = [a for a in pre_second if "tiktok" in a["_meta"]["orig_name"].lower()]
    tk_after = [a for a in deduped if "tiktok" in a["name"].lower()]
    stats["tiktok_before"] = len(tk_before)
    stats["tiktok_after"] = len(tk_after)
    stats["tiktok_list"] = sorted(
        [(a["name"], a["versions"][0]["version"],
          a["versions"][0].get("date", "-")[:10]) for a in tk_after],
        key=lambda x: x[2], reverse=True)
    stats["avg_name_before"] = (sum(len(a["_meta"]["orig_name"]) for a in pre_second)
                                / max(1, len(pre_second)))
    stats["avg_name_after"] = (sum(len(a["name"]) for a in deduped)
                               / max(1, len(deduped)))
    # ---- 远古版本过滤 ----
    # 数据依据(2026-12-20 实测): wp.iosqh.top(情海静态源)1509条全为2023-2024、
    # cdn.realmzer.xyz 125条全为2024, 日期是抓取时间、实际版本更旧, 修改版基本已被服务端拒绝。
    VAR_WORDS = {'plus','pro','bh','lrd','moe','dl','ac','rx','sy','eos','cracked','patched',
                 'multi','beta','alpha','lite','premium','mod','mods','tweak','ultimate',
                 'enhanced','enchanced','reborn','oled','free','paid','stable','vip',
                 '增强版','增强','破解版','破解','免拔卡','换区','汉化','去广告','解锁','会员',
                 '多开','多功能','插件','旗舰版','高级版','国际版','净化','无水印','砸壳','虚拟定位','版'}
    ANCIENT_HOSTS = {'wp.iosqh.top', 'cdn.realmzer.xyz'}
    def famkey(name):
        n = name.lower()
        norm = re.sub(r'[\s\-_·•\[\]()（）]+', '', n)
        for b in ('tiktok', 'youtube', 'instagram'):
            if b in norm:
                return b
        toks = [t for t in re.split(r'[^a-z0-9\u4e00-\u9fff]+', n) if t and t not in VAR_WORDS]
        if not toks:
            return norm
        if re.fullmatch(r'[a-z0-9]+', toks[0]):
            t = re.sub(r'^(bh|dl)', '', toks[0]) if len(toks[0]) > 5 else toks[0]
            return t + ' ' + toks[1] if len(toks) > 1 and re.fullmatch(r'[a-z0-9]+', toks[1]) else t
        return toks[0]
    from collections import defaultdict, Counter
    fam = defaultdict(list)
    for a in deduped:
        fam[famkey(a["name"])].append(a)
    def major(a):
        m = re.match(r'(\d+)', a["versions"][0]["version"])
        return int(m.group(1)) if m else None
    kw_before = {kw: sum(1 for a in deduped if kw in a["name"].lower())
                 for kw in ('tiktok', 'youtube', 'instagram', '微信')}
    year_before = Counter(a["_meta"]["dt"].year if a["_meta"]["dt"] else None for a in deduped)
    reasons, kept = Counter(), []
    for a in deduped:
        m, t = a["_meta"], a["_meta"]["dt"]
        fk = famkey(a["name"]); f = fam[fk]
        fmax = max([x["_meta"]["dt"] for x in f if x["_meta"]["dt"]], default=None)
        fmaj = max([major(x) or 0 for x in f], default=0)
        r = None
        if t and t < datetime(2022, 1, 1, tzinfo=timezone.utc):
            r = 'pre2022'
        elif t and t < datetime(2023, 1, 1, tzinfo=timezone.utc) and not (m["github"] and len(f) == 1):
            r = 'pre2023'
        elif t and t < datetime(2025, 1, 1, tzinfo=timezone.utc) and m["host"] in ANCIENT_HOSTS:
            r = 'ancient_static_host'
        elif t and len(f) > 1 and fmax and fmax >= NOW - timedelta(days=183) \
                and t < fmax - timedelta(days=548):
            r = 'family_old_variant'
        elif t and len(f) > 1 and fmax and not m["github"] and t < fmax - timedelta(days=730):
            r = 'family_stale_nongh'
        elif fk in ('tiktok', 'youtube', 'instagram') and major(a) and major(a) >= 10 \
                and fmaj >= 40 and major(a) < fmaj * 0.7:
            r = 'version_lag'
        if r:
            reasons[r] += 1
        else:
            kept.append(a)
    stats["filter_before"] = len(deduped)
    stats["filter_reasons"] = dict(reasons)
    stats["kw_before"] = kw_before
    stats["kw_after"] = {kw: sum(1 for a in kept if kw in a["name"].lower()) for kw in kw_before}
    stats["year_before"] = {str(k): v for k, v in sorted(year_before.items(), key=lambda x: str(x[0]))}
    stats["year_after"] = {str(k): v for k, v in sorted(
        Counter(a["_meta"]["dt"].year if a["_meta"]["dt"] else None for a in kept).items(),
        key=lambda x: str(x[0]))}
    deduped = kept
    stats["tiktok_after"] = stats["kw_after"]["tiktok"]
    stats["tiktok_list"] = sorted(
        [(a["name"], a["versions"][0]["version"],
          a["versions"][0].get("date", "-")[:10]) for a in deduped
         if "tiktok" in a["name"].lower()], key=lambda x: x[2], reverse=True)
    deduped.sort(key=lambda a: (a["_meta"]["dt"] is not None,
                                a["_meta"]["dt"].timestamp() if a["_meta"]["dt"] else 0),
                 reverse=True)
    stats["no_date"] = sum(1 for a in deduped if a["_meta"]["dt"] is None)
    catalog = {
        "name": "全覆盖清洗源目录",
        "generatedAt": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total": len(deduped),
        "apps": [{
            "name": a["name"],
            "bundleIdentifier": a["bundleIdentifier"],
            "developerName": a["developerName"],
            "iconURL": a["iconURL"],
            "subtitle": a.get("subtitle", ""),
            "description": a.get("localizedDescription", ""),
            "screenshotURLs": a.get("screenshotURLs", []),
            "tintColor": a.get("tintColor", ""),
            "category": categorize(a),
            "upstream": a["_meta"]["src"],
            "githubDirect": a["_meta"]["github"],
            "version": a["versions"][0]["version"],
            "date": a["versions"][0].get("date", ""),
            "size": a["versions"][0].get("size", 0),
            "minOSVersion": a["versions"][0].get("minOSVersion", ""),
            "downloadURL": a["versions"][0]["downloadURL"],
        } for a in deduped],
    }
    (OUT_DIR / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    stats["with_desc"] = sum(1 for a in deduped if a.get("localizedDescription"))
    stats["with_shots"] = sum(1 for a in deduped if a.get("screenshotURLs"))
    # 分拆小源：精选(近90天,GitHub直连优先,上限1000) / 中文上游，避免大源列表卡顿
    cutoff = NOW - timedelta(days=90)
    recent = [a for a in deduped if a["_meta"]["dt"] and a["_meta"]["dt"] >= cutoff]
    recent.sort(key=lambda a: (1 if a["_meta"]["github"] else 0,
                               a["_meta"]["dt"].timestamp()), reverse=True)
    featured = sorted(recent[:1000],
                      key=lambda a: a["_meta"]["dt"].timestamp(), reverse=True)
    cn_srcs = {"小王聚合", "Tony", "WuXu", "Laincat"}
    cn_apps = [a for a in deduped if a["_meta"]["src"] in cn_srcs]
    stats["featured"] = len(featured)
    stats["cn"] = len(cn_apps)
    for fname, subset, sname, ident, sub in [
            ("featured.json", featured, "精选源", "com.hanok111.allsource.featured",
             "近90天更新 · GitHub直连优先 · 带简介"),
            ("cn.json", cn_apps, "中文源", "com.hanok111.allsource.cn",
             "中文修改版 · 带简介")]:
        sub_source = {
            "name": sname, "identifier": ident, "subtitle": sub,
            "description": f"{sname}，共 {len(subset)} 个应用。生成于 {NOW.strftime('%Y-%m-%d %H:%M UTC')}。",
            "iconURL": "", "tintColor": "#2F6FED",
            "featuredApps": [a["bundleIdentifier"] for a in subset[:5]],
            "apps": [{k: v for k, v in a.items() if k != "_meta"} for a in subset],
            "news": [],
        }
        (OUT_DIR / fname).write_text(
            json.dumps(sub_source, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8")
    for a in deduped:
        a.pop("_meta", None)

    source = {
        "name": "全覆盖清洗源",
        "identifier": "com.hanok111.allsource",
        "subtitle": "多源合并 · 去重清洗 · 按日期倒序",
        "description": f"合并 {sum(1 for r in report if r[1] == '成功')} 个上游源，去重后 {len(deduped)} 个应用。生成于 {NOW.strftime('%Y-%m-%d %H:%M UTC')}。",
        "iconURL": "",
        "tintColor": "#2F6FED",
        "featuredApps": [a["bundleIdentifier"] for a in deduped[:5]],
        "apps": deduped,
        "news": [],
    }
    out_path = OUT_DIR / "source.json"
    out_path.write_text(json.dumps(source, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    final_size = out_path.stat().st_size

    data = json.loads(out_path.read_text(encoding="utf-8"))
    assert data["name"] and data["identifier"] and isinstance(data["apps"], list)
    for a in data["apps"]:
        assert a["name"] and a["bundleIdentifier"] and len(a["versions"]) == 1, a
        assert a["versions"][0]["downloadURL"].startswith("http"), a["name"]
    random.seed(42)
    sample = random.sample(data["apps"], min(20, len(data["apps"])))
    assert all(a["versions"][0]["downloadURL"] for a in sample)
    checks = data["apps"][:3] + random.sample(data["apps"], 2)

    lines = ["# 全覆盖清洗源构建报告\n", f"生成时间: {NOW.strftime('%Y-%m-%d %H:%M UTC')}\n",
             "## 上游源拉取结果\n", "| 源 | 状态 | 有效条目 | 原始大小 |", "|---|---|---:|---:|"]
    for name, status, kept, size in report:
        lines.append(f"| {name} | {status} | {kept} | {size/1024:.0f} KB |")
    lines += ["\n## 清洗统计\n",
              f"- 合并前有效条目总数: **{total_before}**",
              f"- 去重后总数: **{len(deduped)}**（去掉重复 {total_before - len(deduped)} 条）",
              f"- 异常日期置空: **{stats['anomaly_dates']}** 处（处理全量条目时计数）",
              f"- 无日期排最后: **{stats['no_date']}** 个",
              f"- 版本按文件名修正: **{stats['version_fixed']}** 处",
              f"- 无下载链接丢弃: **{stats['dropped_no_url']}** 条",
              f"- 最终文件大小: **{final_size/1024:.0f} KB**（{final_size/1048576:.2f} MB）",
              f"- 二次去重(清洗后同名): {stats.get('pre_second',0)} -> {stats.get('filter_before',0)} 条"
              f"（同名合并去掉 {stats.get('name_merged',0)} 条；同名不同作者保留组 {stats.get('name_kept_groups',0)} 组）",
              f"- 名称平均长度: {stats.get('avg_name_before',0):.1f} -> {stats.get('avg_name_after',0):.1f} 字符",
              f"- TikTok 相关条目: {stats.get('tiktok_before',0)} -> {stats.get('tiktok_after',0)} 条",
              f"- 远古过滤: {stats.get('filter_before',0)} -> {len(deduped)} 条, 按规则删 {stats.get('filter_reasons',{})}",
              f"- 热门族过滤前后: {stats.get('kw_before',{})} -> {stats.get('kw_after',{})}",
              f"- 日期年份分布: {stats.get('year_before',{})} -> {stats.get('year_after',{})}"]
    lines += ["\n## TikTok 保留清单\n", "| 名称 | 版本 | 日期 |", "|---|---|---|"]
    for nm, ver, dt in stats.get("tiktok_list", []):
        lines.append(f"| {nm} | {ver} | {dt} |")
    for ref in ("小王聚合", "Accretion"):
        if ref in raw_sizes:
            lines.append(f"- 对比 {ref} 全量原始大小: {raw_sizes[ref]/1024:.0f} KB"
                         f"（{raw_sizes[ref]/1048576:.2f} MB），清洗源为其 {final_size/raw_sizes[ref]*100:.0f}%")
    lines += ["\n## 抽查 5 个应用\n", "| 名称 | 版本 | 日期 | 下载主机 |", "|---|---|---|---|"]
    for a in checks:
        v = a["versions"][0]
        lines.append(f"| {a['name']} | {v['version']} | {v.get('date', '-')} | {urlparse(v['downloadURL']).netloc} |")
    lines += ["\n## 验证\n",
              "- source.json 合法 JSON，含 name/identifier/apps[]，每 app 含 versions[1] 且 downloadURL 非空：通过",
              "- 随机抽查 20 条 downloadURL 非空：通过"]
    (OUT_DIR / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n合并前 {total_before} -> 去重后 {len(deduped)}, 最终 {final_size/1024:.0f} KB")
    print(f"异常日期 {stats['anomaly_dates']}, 版本修正 {stats['version_fixed']}, 无日期 {stats['no_date']}")


if __name__ == "__main__":
    main()
