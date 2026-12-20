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
    if any(k in b for k in ("baka", "synthetic", "unknown", "placeholder")):
        return True
    return bool(re.search(r"[0-9a-f]{16,}", b))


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
    subtitle = (app.get("subtitle") or "").strip()[:80]
    desc = re.sub(r"\s+", " ", (app.get("localizedDescription") or app.get("description") or "").strip())[:80]
    out = {
        "name": name[:80],
        "bundleIdentifier": bid if bid else "com.allsource." + (norm_name(name)[:40] or "app"),
        "developerName": (app.get("developerName") or app.get("developer") or src_name)[:60],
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
    if desc and not subtitle:
        out["localizedDescription"] = desc
    host = urlparse(v["downloadURL"]).netloc.lower()
    out["_meta"] = {
        "src": src_name, "prio": src_prio, "host": host, "dt": v["_dt"],
        "vt": version_tuple(v["version"]),
        "github": host in ("github.com", "objects.githubusercontent.com",
                           "release-assets.githubusercontent.com"),
        "synthetic": is_synthetic_bundle(bid), "norm": norm_name(name),
    }
    return out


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
    deduped = list(best3.values())
    deduped.sort(key=lambda a: (a["_meta"]["dt"] is not None,
                                a["_meta"]["dt"].timestamp() if a["_meta"]["dt"] else 0),
                 reverse=True)
    stats["no_date"] = sum(1 for a in deduped if a["_meta"]["dt"] is None)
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
              f"- 最终文件大小: **{final_size/1024:.0f} KB**（{final_size/1048576:.2f} MB）"]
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
