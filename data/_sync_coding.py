#!/usr/bin/env python3
"""把 AIPlanHub 快照里的 Coding 数据映射成本站 schema，生成 coding_data.py。

用法：
    python3 data/_sync_coding.py

上游快照保存在 data/_upstream/coding-2026-12-10.json（由 AIPlanHub 的
scripts/data.js 解析而来）。上游更新后，换快照并改 SNAPSHOT 常量即可。
本脚本只处理 Coding 分类；Token/Video/Image/Audio 仍由 _generate_data.py 手工维护。
"""
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SNAPSHOT = BASE_DIR / "_upstream" / "coding-2026-12-10.json"
OUTPUT = BASE_DIR / "coding_data.py"

# ---------------------------------------------------------------- 平台元数据
# rating 取自上游 RATINGS；blurb / tags / headline 为本站编辑口径（headline 自动生成）。
PROVIDER_META = {
    "智谱AI": {
        "id": "coding-zhipu", "name": "智谱AI", "type": "vendor",
        "url": "https://www.bigmodel.cn/invite?icode=naEahtDGpOp7hfCi6MPFVunfet45IvM%2BqDogImfeLyI%3D",
        "blurb": "GLM-5.4/5.3/5.3-Flash，积分制三档，官方价 ¥118 起，比第三方贵一截",
        "tags": ["GLM", "积分制", "涨价"],
    },
    "z.ai": {
        "id": "coding-zai", "name": "z.ai", "type": "aggregator",
        "url": "https://z.ai/subscribe",
        "blurb": "GLM 国际版，仅 5.4/5.3/5.3-Flash 三款，$18 起且季/年付有折扣",
        "tags": ["GLM国际版", "美元", "仅GLM"],
    },
    "Kimi": {
        "id": "coding-kimi", "name": "Kimi", "type": "vendor",
        "url": "https://kimi-bot.com/activities/zh-cn/invite/share?scenario=invite&from=share_poster&invitation_code=22K28A",
        "blurb": "K3/K2.7-Code 五档 Go/Plus/Pro/Max/Ultra，最低档不含 Kimi Code",
        "tags": ["Kimi", "Coding", "五档"],
    },
    "MiniMax": {
        "id": "coding-minimax", "name": "MiniMax", "type": "vendor",
        "url": "https://platform.minimaxi.com/subscribe/token-plan",
        "blurb": "M3.1-Flash 单模型，Go/Explore/Build 三档，¥49 起",
        "tags": ["MiniMax", "M3.1", "单模型"],
    },
    "字节·方舟": {
        "id": "coding-bytedance", "name": "字节·方舟", "type": "vendor",
        "url": "https://volcengine.com/L/RYnDeTYySYQ/",
        "blurb": "Auto 智能路由 + 双层计费，Lite/Pro 双档，首月 2.5 折",
        "tags": ["双层计费", "Auto", "首月低价"],
    },
    "阿里·百炼": {
        "id": "coding-aliyun", "name": "阿里·百炼", "type": "vendor",
        "url": "https://bailian.console.aliyun.com/",
        "blurb": "Qwen3.7-Plus 等 6 款，Pro 固定 ¥200/月、90,000 次/月限量抢购",
        "tags": ["Qwen", "限量", "按次"],
    },
    "移动云": {
        "id": "coding-yidong", "name": "移动云", "type": "vendor",
        "url": "https://ecloud.10086.cn/portal/act/codingplan",
        "blurb": "MiniMax-M2.5 单模型，Lite/Pro 双档，首月 ¥7.9 起",
        "tags": ["MiniMax", "首月低价", "禁止API"],
    },
    "联通云": {
        "id": "coding-liantong", "name": "联通云", "type": "vendor",
        "url": "https://support.cucloud.cn/document/127/591/2357.html?id=2357&arcid=7015",
        "blurb": "DeepSeek/MiniMax/Kimi/Qwen 九款，运营商云，高峰 429 限流",
        "tags": ["多模型", "429限流", "禁止API"],
    },
    "国家超算互联网": {
        "id": "coding-supercomp", "name": "国家超算互联网", "type": "vendor",
        "url": "https://www.scnet.cn/ac/openapi/doc/2.0/moduleapi/codingplan/subscriptionnotice.html",
        "blurb": "MiniMax-M2.5 / Qwen3-235B，Lite/Pro 双档，¥20 起全站最低价",
        "tags": ["MiniMax", "Qwen", "低价"],
    },
    "蓝耘元生代云": {
        "id": "coding-lanyun", "name": "蓝耘元生代云", "type": "aggregator",
        "url": "https://console.lanyun.net/#/register",
        "blurb": "仅 MiniMax-M2.5 / Step-3.5-Flash / GLM-5.1 三款，模型最陈旧",
        "tags": ["GLM", "模型陈旧", "差异化扣额"],
    },
    "腾讯·Coding": {
        "id": "coding-tencent", "name": "腾讯·Coding", "type": "vendor",
        "url": "https://console.cloud.tencent.cn/tokenhub/codingplan?regionId=1",
        "blurb": "仅 Auto 智能路由（GLM-5 已下线），Lite/Pro 双档，当前售罄",
        "tags": ["Auto", "售罄", "GLM已下线"],
    },
    "讯飞星辰": {
        "id": "coding-iflytek", "name": "讯飞星辰", "type": "vendor",
        "url": "https://maas.xfyun.cn/packageSubscription",
        "blurb": "Spark X2 Agent 领衔，高效/速通双档，速率与抵扣倍率偏高",
        "tags": ["Spark", "GLM", "Kimi"],
    },
    "稳明光语纪": {
        "id": "coding-wenming", "name": "稳明光语纪", "type": "aggregator",
        "url": "https://wenming7.cn/sales?ref=6FRFQW2D",
        "blurb": "GLM-5.3 按次套餐四档，赠 DS-V4-Flash-0731 2000 次",
        "tags": ["GLM", "按次", "赠送"], "featured": True,
    },
    "WM AI": {
        "id": "coding-wmai", "name": "WM AI", "type": "aggregator",
        "url": "https://wenming7.com/sales",
        "blurb": "23 款模型按官方 API 价 1× 直用，$6 起六档，免费档日送 qwen3.8-27B",
        "tags": ["多模型", "美元", "按量"],
    },
    "阶跃星辰": {
        "id": "coding-jieyue", "name": "阶跃星辰", "type": "vendor",
        "url": "https://platform.stepfun.com",
        "blurb": "Step-5 领衔 10 款（含语音全家桶），Credit 月池制四档",
        "tags": ["Step", "Credit", "语音"],
    },
    "快手 StreamLake": {
        "id": "coding-kuaishou", "name": "快手StreamLake", "type": "vendor",
        "url": "https://www.streamlake.com/marketing/coding-plan",
        "blurb": "自研 KAT-Coder-Pro V2.5 三款，按 Prompts 计费四档，禁止 API",
        "tags": ["KAT", "Prompts计费", "禁止API"],
    },
    "OpenDesign": {
        "id": "coding-opendesign", "name": "OpenDesign", "type": "vendor",
        "url": "https://open-design.ai/zh/pricing/",
        "blurb": "Coding/Design 双线四档，$10 起、月额度 $220 起，旗舰池 21 款",
        "tags": ["多模型", "美元", "设计"],
    },
    "TaoToken": {
        "id": "coding-taotoken", "name": "TaoToken", "type": "aggregator",
        "url": "https://taotoken.net/",
        "blurb": "GLM-5.3-Flash + DS-V4-Flash 双 Flash 三档，明文禁智能体",
        "tags": ["GLM", "DeepSeek", "禁Agent"],
    },
    "CommandCode": {
        "id": "coding-commandcode", "name": "CommandCode", "type": "vendor",
        "url": "https://commandcode.ai/pricing",
        "blurb": "闭源旗舰覆盖全，$1 起七档，GOAT $10 换 $100 额度",
        "tags": ["多模型", "美元", "闭源旗舰"],
    },
    "Ollama": {
        "id": "coding-ollama", "name": "Ollama", "type": "vendor",
        "url": "https://ollama.com/pricing",
        "blurb": "云模型按 token 计费，Free/Pro/Max/Team 四档，单价全公开",
        "tags": ["按token", "透明定价", "本地部署"],
    },
    "优云智算": {
        "id": "coding-youyun", "name": "优云智算", "type": "aggregator",
        "url": "https://passport.compshare.cn/register",
        "blurb": "UCloud 旗下，12 款模型按 1~3x 倍率抵扣，六档 ¥49 起",
        "tags": ["UCloud", "倍率抵扣", "多模型"],
    },
    "OpenCode Go": {
        "id": "coding-opencode", "name": "OpenCode Go", "type": "aggregator",
        "url": "https://opencode.ai/",
        "blurb": "46 款开源编程模型，Go/Go Plus/Go Teams 三档，$10 起",
        "tags": ["多模型", "美元", "开源模型"], "featured": True,
    },
    "xKiro": {
        "id": "coding-xkiro", "name": "xKiro", "type": "aggregator",
        "url": "https://xkiro.com/ref/3Y9VZSF",
        "blurb": "143 款目录 / 43 款免费，六档 $0-250，部分模型被指降智",
        "tags": ["多模型", "美元", "路由聚合"], "featured": False,
    },
    "ChatGPT": {
        "id": "coding-chatgpt", "name": "ChatGPT", "type": "vendor",
        "url": "https://chatgpt.com/pricing",
        "blurb": "OpenAI 官方，Plus/Business（原 Team）双档 $20/$25，GPT-5.4/Codex/Image-2",
        "tags": ["多模态", "Coding", "图片生成"],
    },
    "Charm Hyper": {
        "id": "coding-charm", "name": "Charm Hyper", "type": "aggregator",
        "url": "https://hyper.charm.land/",
        "blurb": "Shred 五档 + Bundle 三档，$10 起；同价积分较旧版缩水约 7 倍",
        "tags": ["多模型", "美元", "积分缩水"],
    },
    "OpenStarry": {
        "id": "coding-openstarry", "name": "OpenStarry", "type": "aggregator",
        "url": "https://api.openstarry.com/auth?mode=register&aff=X6K8",
        "blurb": "体验/星序/星创/自选四档 ¥5 起，套餐结构多次翻转、稳定性存疑",
        "tags": ["低价", "多模型", "结构不稳"],
    },
    "Meituan CatPaw": {
        "id": "coding-meituan", "name": "Meituan CatPaw", "type": "vendor",
        "url": "https://catpaw.meituan.com/",
        "blurb": "美团免费 AI IDE（类 Cursor），需下载客户端",
        "tags": ["免费", "美团", "IDE"],
    },
    "AtomCode": {
        "id": "coding-atomcode", "name": "AtomCode", "type": "aggregator",
        "url": "https://atomcode.atomgit.com/",
        "blurb": "昇腾社区官方，三档限时免费，Lite 体验版每日 2000 名额",
        "tags": ["免费", "昇腾", "限时"],
    },
    "商汤SenseNova": {
        "id": "coding-sensenova", "name": "商汤SenseNova", "type": "vendor",
        "url": "https://www.sensenova.cn/token-plan",
        "blurb": "SenseNova 6.8 Flash-Lite 免费公测，60,000 积分/5h 全场最高",
        "tags": ["免费", "自研模型"],
    },
}

# 已下架：百度·千帆经典 Coding Plan（上游归档数据）
ARCHIVED_BAIDU = {
    "id": "discontinued-baidu", "category": "discontinued", "name": "百度·千帆（已下架）",
    "type": "vendor", "url": "https://cloud.baidu.com/product/codingplan.html",
    "blurb": "经典 Coding Plan 已于 2026-06-25 停止续费、7 月迁移至 Token Plan 个人版；已购用户服务周期内不受影响",
    "rating": 3.0, "headline": "已下架 · 迁移 Token Plan",
    "tags": ["已下架", "迁移Token"], "asOf": "2026-07-12",
}

# ---------------------------------------------------------------- 模型
# 长目录平台只展示代表性模型，完整目录见「额外权益」文案；上限 12 个。
MODELS_OVERRIDE = {
    "xKiro": ["GPT-6.2 Astra", "Gemini 4 Argon", "Claude Opus 5.5", "Claude Sonnet 5",
              "Kimi K3.1 Pro", "GLM-5.4", "Qwen4 Max", "DeepSeek V4.1 Flash",
              "MiniMax M4", "Grok 4.7"],
    "CommandCode": ["GPT-5.6 Sol", "Claude Sonnet 5", "Gemini 3.7 Flash", "GLM-5.3",
                    "DeepSeek V4.1 Flash", "Kimi-K3", "Qwen3.8 Max", "MiniMax M3",
                    "Grok 4.6", "MiMo V2.5 Pro"],
    "OpenCode Go": ["Claude Sonnet 5", "GPT-6 Luna", "GLM-5.3", "DeepSeek V4.1 Flash",
                    "Kimi-K3", "Qwen3.8 Max", "MiniMax M3", "MiMo V2.6 Flash",
                    "LongCat 2.5 Preview", "Grok 4.6"],
    "OpenStarry": ["GLM-5.2", "Qwen3.7-Max", "Kimi-K3", "DeepSeek-V4-Pro",
                   "MiniMax-M3", "MiMo-V2.5-Pro", "GLM-5.3-Flash", "DeepSeek-V4-Flash"],
    "Charm Hyper": ["Prism", "GLM-5.4", "DeepSeek-V4.1-Flash", "Kimi-K3.1-Pro",
                    "Qwen4-Max", "MiniMax-M3", "GPT-OSS-120B", "Gemma-4-26B-A4B-IT"],
    "WM AI": ["Claude Opus 5", "Claude Fable-5", "GPT-5.6 Sol", "GPT-5.4",
              "GLM-5.3", "DeepSeek-V4-Pro", "Qwen3.8-Max", "Kimi-K3"],
    "OpenDesign": ["GPT-6-Luna", "Claude-Haiku-5.5", "GLM-5.3-Flash-X", "DeepSeek-V4.1-Flash",
                   "Kimi-K2.7-Code", "MiniMax-M3.1-Flash", "MiMo-V2.6-Flash", "Hunyuan-H4-Flash"],
    "Ollama": ["DeepSeek-V4.1-Flash", "GLM-5.3", "MiniMax-M3.1-Flash", "Kimi-K3",
               "Qwen3.8-Max", "GPT-5.6-Luna"],
    "Meituan CatPaw": ["Claude Opus 5.5", "Claude Sonnet 4.5", "GPT-6 Sol", "GPT-6 Luna",
                       "DeepSeek V3.2", "Command A"],
}
# 单套餐级模型覆盖（优先级高于平台级）
PLAN_MODELS_OVERRIDE = {
    ("稳明光语纪", "Lite"): ["GLM-5.3", {"code": "deepseek-v4-flash-0731", "isBonus": True}],
    ("稳明光语纪", "Pro"): ["GLM-5.3", {"code": "deepseek-v4-flash-0731", "isBonus": True}],
    ("稳明光语纪", "Plus"): ["GLM-5.3", {"code": "deepseek-v4-flash-0731", "isBonus": True}],
    ("稳明光语纪", "Max"): ["GLM-5.3", {"code": "deepseek-v4-flash-0731", "isBonus": True}],
    ("讯飞星辰", "高效版"): ["Spark X2 Agent", "Auto", "DeepSeek-V4-Flash-0731", "GLM-5.2",
                             "DeepSeek-V4-Pro", "Kimi-K2.6", "MiniMax-M2.5", "Qwen3-Coder-Next-FP8"],
    ("讯飞星辰", "速通版"): ["Spark X2 Agent", "DeepSeek-V4-Flash-0731", "GLM-5.2",
                             "DeepSeek-V4-Pro", "Kimi-K2.7-Code"],
    ("字节·方舟", "Lite"): ["Auto", "GLM-5.4", "GLM-5.3", "Kimi-K3.1-Pro", "Kimi-K2.7-Code",
                            "Doubao-Seed-2.1-pro", "Doubao-Seed-2.1-lite", "MiniMax-M3",
                            "DeepSeek-V4-Pro", "DeepSeek-V4.1-Flash"],
    ("字节·方舟", "Pro"): ["Auto", "GLM-5.4", "GLM-5.3", "Kimi-K3.1-Pro", "Kimi-K2.7-Code",
                           "Doubao-Seed-2.1-pro", "Doubao-Seed-2.1-lite", "MiniMax-M3",
                           "DeepSeek-V4-Pro", "DeepSeek-V4.1-Flash"],
    ("Kimi", "Go"): [],
    ("OpenStarry", "体验套餐"): ["GLM-5.2", "Qwen3.7-Max", "Kimi-K3", "DeepSeek-V4-Pro"],
    ("OpenStarry", "自选套餐"): ["GLM-5.3", "Qwen3.8-Max", "Kimi-K3", "DeepSeek-V4.1-Flash",
                                 "MiniMax-M3.1-Flash", "MiMo-V2.6-Flash"],
    ("ChatGPT", "Plus"): ["GPT-5.4", "GPT-5.3-Codex", "GPT-Image-2"],
    ("ChatGPT", "Team"): ["GPT-5.4", "GPT-5.3-Codex", "GPT-Image-2"],
    ("AtomCode", "Lite体验版"): ["Qwen4-35B-A3B", "GLM-5.3-Flash"],
}

# ---------------------------------------------------------------- 套餐展示口径
# name: 显示名（上游档位名里嵌了价格时去掉）
PLAN_NAME = {
    ("ChatGPT", "Team"): "Business",
    ("Charm Hyper", "Shred Diet $10"): "Shred Diet",
    ("Charm Hyper", "Shred Classic $20"): "Shred Classic",
    ("Charm Hyper", "Shred Energy $50"): "Shred Energy",
    ("Charm Hyper", "Shred Nitro $100"): "Shred Nitro",
    ("Charm Hyper", "Shred Animal $200"): "Shred Animal",
    ("Charm Hyper", "Bundle $5"): "Bundle 5",
    ("Charm Hyper", "Bundle $10"): "Bundle 10",
    ("Charm Hyper", "Bundle $20"): "Bundle 20",
}
# billingLabel / periodDays 覆盖
PLAN_BILLING = {
    ("Charm Hyper", "Bundle 5"): ("一次性", None),
    ("Charm Hyper", "Bundle 10"): ("一次性", None),
    ("Charm Hyper", "Bundle 20"): ("一次性", None),
    ("OpenDesign", "Go"): ("月度按次", 30),
    ("Ollama", "Pro"): ("月度按次", 30),
}
# badge 覆盖（其余按价格自动分档）
PLAN_BADGE = {
    ("腾讯·Coding", "Lite"): "售罄",
    ("腾讯·Coding", "Pro"): "售罄",
    ("讯飞星辰", "速通版"): "活动",
    ("OpenStarry", "体验套餐"): "入门",
}
# highlight 覆盖（上游 firstMonth / soldOut 之外的补充）
PLAN_HIGHLIGHT = {
    ("讯飞星辰", "速通版"): "首购¥699",
    ("稳明光语纪", "Lite"): "赠 2000 次 DS-V4-Flash",
    ("稳明光语纪", "Pro"): "赠 2000 次 DS-V4-Flash",
    ("稳明光语纪", "Plus"): "赠 2000 次 DS-V4-Flash",
    ("稳明光语纪", "Max"): "赠 2000 次 DS-V4-Flash",
    ("CommandCode", "GOAT"): "$10 → $100 额度",
    ("CommandCode", "Pro"): "$20 → $110 额度",
    ("OpenDesign", "Go"): "首月 $8 · 月额度 $220",
    ("OpenDesign", "Go Plus"): "首月 $16 · 月额度 $310",
    ("OpenDesign", "Go Pro"): "首月 $80 · 月额度 $780",
    ("OpenDesign", "Go Max"): "首月 $160 · 月额度 $1,410",
    ("TaoToken", "Max"): "双 Flash · 6000次/5h",
    ("xKiro", "Pro"): "季付9折 · 年付8折",
    ("xKiro", "Max"): "季付9折 · 年付8折",
}
# tags 覆盖（默认继承同名旧套餐，其次按模型自动生成）
PLAN_TAGS = {
    ("ChatGPT", "Plus"): ["多模态", "Coding"],
    ("ChatGPT", "Business"): ["多模态", "Coding", "团队"],
    ("OpenDesign", "Go"): ["多模型", "美元", "设计"],
    ("CommandCode", "GOAT"): ["闭源旗舰", "美元", "高杠杆"],
    ("WM AI", "Free"): ["免费", "多模型"],
    ("xKiro", "Free"): ["免费", "500K/天"],
}

# 美元额度型套餐不把 $ 额度塞进次数/请求量列
DOLLAR_PLATFORMS = {"WM AI", "OpenDesign", "OpenCode Go", "xKiro", "Charm Hyper"}
# 月度额度单位：积分制平台显示 Credits，快手显示 Prompts
QUOTA_UNITS = {"智谱AI": "credit", "z.ai": "credit", "阶跃星辰": "credit", "快手 StreamLake": "prompt"}
# 上游档位改名：旧名字 → 新名字，用于继承旧的 tags
RENAMES = {
    "Kimi": {"Andante": "Go", "Moderato": "Plus", "Allegretto": "Pro", "Allegro": "Max"},
    "MiniMax": {"Plus": "Go", "Max": "Explore", "Ultra": "Build"},
    "OpenStarry": {"星序版(周)": "星序版"},
}

FAMILY_TAGS = [
    ("glm", "GLM"), ("deepseek", "DeepSeek"), ("kimi", "Kimi"), ("qwen", "Qwen"),
    ("minimax", "MiniMax"), ("gpt", "GPT"), ("opus", "Claude"), ("sonnet", "Claude"),
    ("claude", "Claude"), ("gemini", "Gemini"), ("grok", "Grok"), ("mimo", "MiMo"),
    ("step", "Step"), ("spark", "Spark"), ("doubao", "Doubao"), ("prism", "Prism"),
]


def norm_model(name: str) -> str:
    s = name.strip().lower().replace("×", "x")
    s = re.sub(r"[^a-z0-9.+]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def load_old_data():
    """读取当前 plans.json，按 (providerId, planName) 继承策划标签与本站开通链接
    （上游快照里的链接可能带 AIPlanHub 自己的邀请码，不能直接沿用）。"""
    path = BASE_DIR / "plans.json"
    if not path.exists():
        return {}, {}
    plans = json.loads(path.read_text(encoding="utf-8"))
    tags, links = {}, {}
    for p in plans:
        if p.get("providerId", "").startswith("coding-"):
            key = (p["providerId"], p["planName"])
            tags[key] = p.get("tags") or []
            if p.get("subscribeUrl"):
                links[key] = p["subscribeUrl"]
    return tags, links


def auto_tags(models, currency, price):
    tags = []
    if price == 0:
        tags.append("免费")
    if currency == "USD":
        tags.append("美元")
    if len(models) >= 6:
        tags.append("多模型")
    for key, label in FAMILY_TAGS:
        if any(m.startswith(key) for m in models) and label not in tags:
            tags.append(label)
        if len(tags) >= 4:
            break
    return tags[:4]


def pick_models(platform, name, raw_models):
    if (platform, name) in PLAN_MODELS_OVERRIDE:
        raw = PLAN_MODELS_OVERRIDE[(platform, name)]
    elif platform in MODELS_OVERRIDE:
        raw = MODELS_OVERRIDE[platform]
    else:
        raw = raw_models
        if len(raw) > 12:
            raise SystemExit(f"模型过多，请补 MODELS_OVERRIDE: {platform} / {name} = {len(raw)}")
    out = []
    for m in raw:
        if isinstance(m, dict):
            out.append(m)
        else:
            out.append({"code": norm_model(m)})
    return out


USD_PLATFORMS = {"ChatGPT", "z.ai", "xKiro", "OpenCode Go", "CommandCode",
                 "WM AI", "OpenDesign", "Charm Hyper", "Ollama"}


def plan_currency(platform, p):
    if platform in USD_PLATFORMS:
        return "USD"
    return "USD" if p.get("currency") == "$" else "CNY"


def plan_price(platform, name, p):
    if platform == "ChatGPT":
        return 20 if name == "Plus" else 25
    return p.get("monthly")


def plan_usage(platform, p):
    if platform in DOLLAR_PLATFORMS:
        if platform == "CommandCode":
            return {"fiveHour": None, "weekly": None, "monthly": p.get("reqMonth")}
        return {"fiveHour": None, "weekly": None, "monthly": None}
    return {
        "fiveHour": p.get("req5h"),
        "weekly": p.get("reqWeek"),
        "monthly": p.get("reqMonth"),
    }


def plan_cycles(p):
    q = round(p["quarterly"] / 3, 2) if p.get("quarterly") else None
    a = round(p["yearly"] / 12, 2) if p.get("yearly") else None
    return {"quarterly": q, "annual": a}


def fmt_num(v):
    if v is None:
        return None
    if v >= 10000:
        rest = v % 10000
        return f"{v // 10000}万" if rest == 0 else f"{v / 10000:.1f}万"
    return f"{v:,}"


UNIT_LABEL = {"credit": "积分", "prompt": "Prompts", "call": "次",
              "token": "token", "afp": "AFP"}


def usage_highlight(usage, unit):
    if not usage:
        return ""
    label = UNIT_LABEL.get(unit, "")
    for key, suffix in (("fiveHour", "/5h"), ("weekly", "/周"), ("monthly", "/月")):
        v = usage.get(key)
        if v:
            return f"{fmt_num(v)}{label}{suffix}"
    return ""


def short_text(text, limit=20):
    text = (text or "").strip()
    return text if len(text) <= limit else text[:limit] + "…"


def plan_badge(name, price, cny, sold_out, override=None):
    if override:
        return override
    if sold_out:
        return "售罄"
    if price == 0:
        return "免费"
    if "Team" in name or "Teams" in name or "Business" in name or "团队" in name:
        return "团队"
    if cny <= 50:
        return "入门"
    if cny <= 250:
        return "进阶"
    return "旗舰"


def main():
    snap = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    plans = snap["plans"]
    ratings = {r["name"]: r for r in snap["ratings"]}
    old_tags, _ = load_old_data()

    providers = []
    provider_plans = {}
    seen = set()
    for p in plans:
        plat = p["platform"]
        if plat not in PROVIDER_META:
            raise SystemExit(f"缺少平台元数据: {plat}")
        meta = PROVIDER_META[plat]
        if plat not in seen:
            seen.add(plat)
            rating = ratings.get(plat, {}).get("score", 3.0)
            prov = {
                "id": meta["id"], "category": "coding", "name": meta["name"],
                "type": meta["type"], "url": meta["url"], "blurb": meta["blurb"],
                "rating": rating, "headline": "", "tags": meta["tags"],
            }
            if "featured" in meta:
                prov["featured"] = meta["featured"]
            prov["asOf"] = "2026-12-10"
            providers.append(prov)
            provider_plans[plat] = []
        provider_plans[plat].append(p)

    # 自动 headline：最低月付 + 档位数
    for prov in providers:
        plat = next(k for k, v in PROVIDER_META.items() if v["id"] == prov["id"])
        ps = provider_plans[plat]
        cur = plan_currency(plat, ps[0])
        sym = "$" if cur == "USD" else "¥"
        prices = [plan_price(plat, p["name"], p) for p in ps]
        prices = [x for x in prices if x is not None]
        low = min(prices) if prices else 0
        if low == 0 and any(x for x in prices if x):
            prov["headline"] = f"免费起 · {len(ps)} 档"
        elif low == 0:
            prov["headline"] = f"免费 · {len(ps)} 档"
        else:
            low_s = int(low) if float(low).is_integer() else low
            prov["headline"] = f"{sym}{low_s} 起 · {len(ps)} 档"

    tuples, usage_map, cycles_map = [], {}, {}
    for plat, ps in provider_plans.items():
        pid = PROVIDER_META[plat]["id"]
        for p in ps:
            up_name = p["name"]
            name = PLAN_NAME.get((plat, up_name), up_name)
            price = plan_price(plat, name, p)
            currency = plan_currency(plat, p)
            sym = "$" if currency == "USD" else "¥"
            cny = (price or 0) * (7.2 if currency == "USD" else 1)
            sold_out = bool(p.get("soldOut"))
            models = pick_models(plat, up_name, p.get("models") or [])
            q_unit = QUOTA_UNITS.get(plat, "call")
            benefits = list(p.get("benefits") or [])

            label, period = PLAN_BILLING.get(
                (plat, name),
                ("免费" if price == 0 else "月度按次", None if price == 0 else 30),
            )

            old_name = up_name
            for old, new in RENAMES.get(plat, {}).items():
                if new == up_name:
                    old_name = old
                    break
            tags = PLAN_TAGS.get((plat, name))
            if tags is None:
                tags = old_tags.get((pid, old_name)) or None
            if not tags:
                tags = auto_tags([m["code"] for m in models], currency, price)
            if not tags:
                tags = ["按次"]

            usage = plan_usage(plat, p)
            highlight = PLAN_HIGHLIGHT.get((plat, name))
            if highlight is None:
                if sold_out:
                    highlight = "售罄"
                elif p.get("firstMonth"):
                    fm = p["firstMonth"]
                    fm_s = int(fm) if float(fm).is_integer() else fm
                    highlight = f"首月{sym}{fm_s}"
                else:
                    highlight = usage_highlight(usage, q_unit)
                if not highlight and benefits:
                    highlight = short_text(benefits[0])

            badge = plan_badge(name, price, cny, sold_out, PLAN_BADGE.get((plat, name)))

            if sold_out and "售罄" not in benefits:
                benefits = ["售罄"] + benefits

            tuples.append((
                pid, name, None, "CALL", label, price, None, currency, period,
                None, QUOTA_UNITS.get(plat, "call"), None,
                models, benefits, tags, highlight,
                PROVIDER_META[plat]["url"],
                badge, "2026-12-10",
            ))
            key = (pid, name)
            usage_map[key] = usage
            cyc = plan_cycles(p)
            note = "一次性买断" if label == "一次性" else ""
            if cyc["quarterly"] or cyc["annual"] or note:
                cycles_map[key] = {
                    "quarterly": cyc["quarterly"],
                    "annual": cyc["annual"],
                    "note": note,
                }

    # ChatGPT 官方价（上游为第三方转售，不采纳）
    fixed = []
    for t in tuples:
        if t[0] == "coding-chatgpt":
            t = list(t)
            t[5] = 20 if t[1] == "Plus" else 25
            t[15] = f"$20/月" if t[1] == "Plus" else f"$25/人/月"
            t = tuple(t)
        fixed.append(t)
    tuples = fixed

    providers.append(dict(ARCHIVED_BAIDU))
    _validate(providers, tuples)

    lines = [
        "# 本文件由 data/_sync_coding.py 自动生成，请勿手改。",
        "# 源：data/_upstream/coding-2026-12-10.json（AIPlanHub，2026.12.10）",
        "",
        "CODING_PROVIDERS = [",
    ]
    for prov in providers:
        lines.append("    " + repr(prov) + ",")
    lines.append("]")
    lines.append("")
    lines.append("CODING_PLANS = [")
    for t in tuples:
        lines.append("    (" + ", ".join(repr(x) for x in t) + "),")
    lines.append("]")
    lines.append("")
    lines.append("CODING_USAGE = {")
    for k, v in usage_map.items():
        lines.append(f"    {k!r}: {v!r},")
    lines.append("}")
    lines.append("")
    lines.append("CODING_CYCLES = {")
    for k, v in cycles_map.items():
        lines.append(f"    {k!r}: {v!r},")
    lines.append("}")
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"✅ 生成 {OUTPUT.name}: {len(providers)} 个平台 / {len(tuples)} 个套餐")
    print(f"   coding {sum(1 for p in providers if p['category'] == 'coding')} 家 / "
          f"discontinued {sum(1 for p in providers if p['category'] == 'discontinued')} 家")


def _validate(providers, tuples):
    coding = [p for p in providers if p["category"] == "coding"]
    if len(coding) != 29:
        raise SystemExit(f"平台数异常: {len(coding)}")
    if len(tuples) != 101:
        raise SystemExit(f"套餐数异常: {len(tuples)}")
    for t in tuples:
        if len(t[12]) > 12:
            raise SystemExit(f"模型过多: {t[0]} / {t[1]} = {len(t[12])}")
    names = {(t[0], t[1]) for t in tuples}
    if len(names) != len(tuples):
        raise SystemExit("存在重复的 (providerId, planName)")


if __name__ == "__main__":
    main()
