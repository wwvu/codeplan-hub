#!/usr/bin/env python3
"""生成 providers.json 和 plans.json：Coding 取自 coding_data.py（由 _sync_coding.py 从 AIPlanHub 快照映射），其余分类在本文件维护。"""
import json, re, sys
from pathlib import Path

# 所有读写都基于本脚本所在目录（data/），不依赖 CWD
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
from coding_data import (  # noqa: E402  (同目录生成文件，先取 BASE_DIR 再导入)
    CODING_PROVIDERS, CODING_PLANS, CODING_USAGE, CODING_CYCLES,
)

# ============ Providers ============
# Coding 平台由 _sync_coding.py 从 AIPlanHub 快照生成（coding_data.py）；
# Token / Video / Image / Audio / 已下架仍在本文件手工维护。
PROVIDERS = CODING_PROVIDERS + [
    # ---- 已下架 ----
    {"id": "discontinued-jdcloud", "category": "discontinued", "name": "京东云（已下架）", "type": "vendor", "url": "https://www.jdcloud.com/", "blurb": "Coding Plan 已于2026.07.29停止新购、续费及升级；已购套餐有效期内可用", "rating": 1.0, "headline": "已下架 · 仅存量可用", "tags": ["已下架"], "asOf": "2026-07-31"},

    # ---- Token 平台 (9) ----
    {"id": "token-chatgpt", "category": "token", "name": "ChatGPT", "type": "vendor", "url": "https://chatgpt.com/pricing", "blurb": "GPT-5.4 / GPT-Image-2 / GPT-5.3-Codex，Token 方案暂时售罄", "rating": 5.0, "headline": "$100 · 暂时售罄", "tags": ["Token", "暂时售罄"], "asOf": "2026-08-01"},
    {"id": "token-opencode", "category": "token", "name": "OpenCode Go", "type": "aggregator", "url": "https://opencode.ai/", "blurb": "GLM-5.2 / GPT-5.6-Luna / DeepSeek-V4-Pro / Kimi-K2.6，17款模型按量计费", "rating": 4.0, "headline": "$10/月起 · 17款模型", "tags": ["多模型", "美元", "按量"], "asOf": "2026-08-01"},
    {"id": "token-aliyun", "category": "token", "name": "阿里·Token Plan", "type": "vendor", "url": "https://common-buy.aliyun.com/token-plan", "blurb": "按坐席订阅，当前录入标准/高级/尊享 3 档；涵盖 Qwen/DeepSeek/GLM/Kimi，按 Credits 计量", "rating": 3.0, "headline": "¥150/月起 · 当前展示 3 档", "tags": ["坐席制", "多模型", "按 Credits"], "asOf": "2026-08-01"},
    {"id": "token-taotoken", "category": "token", "name": "TaoToken", "type": "aggregator", "url": "https://taotoken.net/", "blurb": "DeepSeek-V4-Pro / Kimi-K3 / GLM-5.2，三档方案含加油包", "rating": 2.0, "headline": "¥59/月起 · 按 Credits", "tags": ["Credits", "GLM", "DeepSeek", "Kimi"], "asOf": "2026-08-01"},
    {"id": "token-fangzhou", "category": "token", "name": "方舟 Agent Plan", "type": "vendor", "url": "https://www.volcengine.com/docs/82379/2366394?lang=zh", "blurb": "DeepSeek-V4-Pro / GLM-5.1 / Kimi-K2.6，AFP 积分制四档", "rating": 2.0, "headline": "¥40/月起 · AFP积分制", "tags": ["AFP", "积分制", "四档"], "asOf": "2026-08-01"},
    {"id": "token-tencent", "category": "token", "name": "腾讯·Token", "type": "vendor", "url": "https://console.cloud.tencent.cn/tokenhub/", "blurb": "Auto / DeepSeek-V4-Flash/Pro / GLM-5.1 / Kimi-K2.5 / Hy3 / Hy3 preview，4档方案", "rating": 1.0, "headline": "¥39/月起 · 4档方案", "tags": ["多模型", "4档", "禁止API"], "asOf": "2026-08-01"},
    {"id": "token-tianyi", "category": "token", "name": "天翼云·Token", "type": "vendor", "url": "https://www.ctyun.cn/act/AI/zhuanxiang", "blurb": "GLM-5 / DeepSeek-V3.2，5档方案，高阶模型高峰期3倍抵扣", "rating": 1.0, "headline": "¥29/月起 · 高峰期3x抵扣", "tags": ["GLM", "DeepSeek", "3x抵扣"], "asOf": "2026-08-01"},
    {"id": "token-alaya", "category": "token", "name": "Alaya Code", "type": "aggregator", "url": "https://codingplan.alayanew.com/docs/billing", "blurb": "GLM-5.2 / GLM-5.1 / DeepSeek-V4-Flash；本站当前仅录入入门版 1 档，其他档位待核实", "rating": 1.0, "headline": "¥199/月 · 当前录入 1 档", "tags": ["GLM", "DeepSeek"], "asOf": "2026-08-01"},
    {"id": "token-xiaomi", "category": "token", "name": "小米·MiMo", "type": "vendor", "url": "https://platform.xiaomimimo.com/#/token-plan", "blurb": "MiMo-V2.5-Pro / MiMo-V2.5，四档方案，Credit ≠ Token", "rating": 1.0, "headline": "¥39/月起 · Credit 倍率", "tags": ["MiMo", "Credit≠Token", "四档"], "asOf": "2026-08-01"},

    # ---- Video (8) ----
    {"id": "video-kling", "category": "video", "name": "快手可灵", "type": "vendor", "url": "https://kling.kuaishou.com/", "blurb": "Kling 3.0 Omni，五档方案含免费档，国产视频生成标杆", "rating": 5.0, "headline": "¥0起 · 5档方案", "tags": ["Kling", "免费档", "视频生成"], "asOf": "2026-08-01"},
    {"id": "video-vidu", "category": "video", "name": "Vidu", "type": "vendor", "url": "https://www.vidu.com/", "blurb": "Vidu 视频生成平台，四档方案含免费档", "rating": 4.0, "headline": "¥0起 · 4档方案", "tags": ["Vidu", "免费档"], "asOf": "2026-08-01"},
    {"id": "video-hailuo", "category": "video", "name": "海螺AI", "type": "vendor", "url": "https://hailuo.ai/", "blurb": "Hailuo 2.3 / Seedance 2.0，五档方案，年付¥55/月起", "rating": 4.0, "headline": "¥55/月起(年付) · 5档", "tags": ["Hailuo", "Seedance", "年付优惠"], "asOf": "2026-08-01"},
    {"id": "video-paivideo", "category": "video", "name": "pai.video", "type": "vendor", "url": "https://pai.video/", "blurb": "PixVerse 视频生成平台，五档方案含免费档", "rating": 4.0, "headline": "¥0起 · 5档方案", "tags": ["PixVerse", "免费档"], "asOf": "2026-08-01"},
    {"id": "video-jimeng", "category": "video", "name": "即梦", "type": "vendor", "url": "https://jimeng.jianying.com/", "blurb": "Seedance 2.0 / 2.0 Mini，五档方案含免费档，字节旗下", "rating": 4.0, "headline": "¥0起 · 5档方案", "tags": ["Seedance", "免费档", "字节"], "asOf": "2026-08-01"},
    {"id": "video-tongyi", "category": "video", "name": "通义万相", "type": "vendor", "url": "https://tongyi.aliyun.com/wanxiang/", "blurb": "万相 2.6，三档方案含免费档，阿里系", "rating": 4.0, "headline": "¥0起 · 3档方案", "tags": ["万相", "免费档", "阿里"], "asOf": "2026-08-01"},
    {"id": "video-runninghub", "category": "video", "name": "RunningHub", "type": "aggregator", "url": "https://www.runninghub.com/", "blurb": "云端 ComfyUI 工作流平台，10档方案，¥29/月起", "rating": 3.0, "headline": "¥29/月起 · 10档方案", "tags": ["ComfyUI", "工作流", "多档"], "asOf": "2026-08-01"},
    {"id": "video-hunyuan", "category": "video", "name": "腾讯混元", "type": "vendor", "url": "https://cloud.tencent.com/product/hunyuan", "blurb": "混元视频 API，四档方案", "rating": 3.0, "headline": "API 制 · 4档方案", "tags": ["混元", "API", "腾讯"], "asOf": "2026-08-01"},

    # ---- Image (6) ----
    {"id": "image-jimeng", "category": "image", "name": "即梦", "type": "vendor", "url": "https://jimeng.jianying.com/", "blurb": "Seedance 2.0，四档方案，¥69/月起，字节旗下", "rating": 5.0, "headline": "¥69/月起 · 4档方案", "tags": ["Seedance", "图片生成", "字节"], "asOf": "2026-08-01"},
    {"id": "image-midjourney", "category": "image", "name": "Midjourney", "type": "vendor", "url": "https://www.midjourney.com/", "blurb": "MJ V7，四档方案，$10/月起（≈¥70）", "rating": 5.0, "headline": "$10/月起 ≈¥70 · 4档", "tags": ["MJ V7", "美元", "图片生成"], "asOf": "2026-08-01"},
    {"id": "image-liblib", "category": "image", "name": "Liblib AI", "type": "aggregator", "url": "https://www.liblib.ai/", "blurb": "WebUI/ComfyUI/Kling/Seedream，六档方案，年付¥429/年起", "rating": 5.0, "headline": "¥429/年起(年付) · 6档", "tags": ["ComfyUI", "多模型", "年付"], "asOf": "2026-08-01"},
    {"id": "image-tongyi", "category": "image", "name": "通义万相", "type": "vendor", "url": "https://tongyi.aliyun.com/wanxiang/", "blurb": "万相 2.6，三档方案，¥72/月起", "rating": 4.0, "headline": "¥72/月起 · 3档方案", "tags": ["万相", "阿里"], "asOf": "2026-08-01"},
    {"id": "image-runninghub", "category": "image", "name": "RunningHub", "type": "aggregator", "url": "https://www.runninghub.com/", "blurb": "云端 ComfyUI 工作流平台，10档方案，¥29/月起", "rating": 3.0, "headline": "¥29/月起 · 10档方案", "tags": ["ComfyUI", "工作流"], "asOf": "2026-08-01"},
    {"id": "image-duiyou", "category": "image", "name": "堆友", "type": "vendor", "url": "https://www.duiyou.com/", "blurb": "国风/设计风格图片平台", "rating": 3.0, "headline": "¥399/年起 · 国风设计", "tags": ["国风", "设计"], "asOf": "2026-08-01"},

    # ---- Audio (4) ----
    {"id": "audio-suno", "category": "audio", "name": "Suno", "type": "vendor", "url": "https://suno.com/", "blurb": "v5.5 AI 音乐生成，三档方案含免费档", "rating": 5.0, "headline": "¥0起 · 3档方案", "tags": ["音乐生成", "免费档", "v5.5"], "asOf": "2026-08-01"},
    {"id": "audio-udio", "category": "audio", "name": "Udio", "type": "vendor", "url": "https://www.udio.com/", "blurb": "AI 音乐生成，三档方案含免费档", "rating": 4.0, "headline": "¥0起 · 3档方案", "tags": ["音乐生成", "免费档"], "asOf": "2026-08-01"},
    {"id": "audio-acestudio", "category": "audio", "name": "Ace Studio", "type": "vendor", "url": "https://www.acestudio.ai/", "blurb": "AI 歌声合成，年付制", "rating": 3.0, "headline": "年付制 · 歌声合成", "tags": ["歌声合成", "年付"], "asOf": "2026-08-01"},
    {"id": "audio-hailuo", "category": "audio", "name": "海螺AI", "type": "vendor", "url": "https://hailuo.ai/", "blurb": "Music 2.6 / Speech 2.8，五档方案含免费档", "rating": 3.0, "headline": "¥0起 · 5档方案", "tags": ["音乐", "语音", "免费档"], "asOf": "2026-08-01"},

    # ---- 中转站 (1) ----
    {"id": "relay-mirage", "category": "relay", "name": "幻境MirageAI", "type": "relay", "url": "https://pay.ldxp.cn/shop/mirage", "blurb": "gpt-5.4 / deepseek-v4-pro / gemini-2.5-flash / agnes-2.0-flash 等37款，按量充值的半公益中转站", "rating": 4.0, "headline": "按量充值 · 37款模型", "tags": ["中转站", "New API", "按量", "半公益"], "asOf": "2026-07-05"},
]

# ============ Plans ============
# 格式: providerId, planName, tier, billingMode, billingLabel, price, originalPrice, currency,
#       periodDays, quotaAmount, quotaUnit, quotaWindow, models, benefits, tags, highlight,
#       subscribeUrl, badge, asOf
# Coding 套餐由 coding_data.py 提供；Token 套餐在本文件维护。
TOKEN_PLANS = [
    # Token 入门 (月付 ≤ ¥100)
    ("token-tencent", "Lite", None, "TOKEN", "按 Token 计费", 39, None, "CNY", 30, 35000000, "token", None, [{"code":"auto"},{"code":"deepseek-v4-flash"},{"code":"glm-5.1"},{"code":"kimi-k2.5"}], ["3500万 Tokens/月", "仅限AI工具使用"], [], "3500万/月", "https://console.cloud.tencent.cn/tokenhub/", "入门", "2026-08-01"),
    ("token-tianyi", "2500万", None, "TOKEN", "按 Token 计费", 29, None, "CNY", 30, 25000000, "token", None, [{"code":"glm-5"},{"code":"deepseek-v3.2"}], ["2500万 Tokens/月"], [], "2500万/月", "https://www.ctyun.cn/act/AI/zhuanxiang", "入门", "2026-08-01"),
    ("token-alaya", "入门版", None, "TOKEN", "按 Token 计费", 199, None, "CNY", 30, 32700000, "token", None, [{"code":"glm-5.2"},{"code":"glm-5.1"},{"code":"deepseek-v4-flash"}], ["3270万 Tokens/月"], [], "3270万/月", "https://codingplan.alayanew.com/docs/billing", "入门", "2026-08-01"),
    ("token-xiaomi", "Lite", None, "CREDITS", "Credit 计费", 39, None, "CNY", 30, 4100000000, "credit", 'month', [{"code":"mimo-v2.5-pro"},{"code":"mimo-v2.5"}], ["4.1B Credits/月", "Credit ≠ Token", "首月¥34.32"], [], "4.1B Credits", "https://platform.xiaomimimo.com/#/token-plan", "入门", "2026-08-01"),
    ("token-fangzhou", "Small", None, "CREDITS", "AFP 积分制", 40, None, "CNY", 30, 20000, "afp", 'month', [{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.6"}], ["20,000 AFP/月"], [], "20,000 AFP/月", "https://www.volcengine.com/docs/82379/2366394?lang=zh", "入门", "2026-08-01"),
    ("token-opencode", "Go", None, "TOKEN", "按量计费", 10, None, "USD", 30, None, "call", '5h', [{"code":"glm-5.2"},{"code":"gpt-5.6-luna"},{"code":"deepseek-v4-pro"},{"code":"kimi-k2.6"},{"code":"grok-4.5"},{"code":"hy3"}], ["17款模型", "$12/5h", "$30/周", "$60/月", "首月$5"], [], "17款·首月$5", "https://opencode.ai/", "进阶", "2026-08-01"),
    ("token-chatgpt", "Token", None, "TOKEN", "按量计费", 100, None, "USD", 30, None, "call", None, [{"code":"gpt-5.4"},{"code":"gpt-image-2"},{"code":"gpt-5.3-codex"}], ["100 刀额度", "暂时售罄"], [], "$100·暂时售罄", "https://chatgpt.com/pricing", "售罄", "2026-08-01"),
    ("token-tencent", "Standard", None, "TOKEN", "按 Token 计费", 99, None, "CNY", 30, 100000000, "token", None, [{"code":"auto"},{"code":"deepseek-v4-flash"},{"code":"glm-5.1"},{"code":"kimi-k2.5"},{"code":"deepseek-v4-pro"},{"code":"hy3"}], ["1亿 Tokens/月", "仅限AI工具使用"], [], "1亿/月", "https://console.cloud.tencent.cn/tokenhub/", "进阶", "2026-08-01"),
    ("token-taotoken", "Lite", None, "CREDITS", "Credit 计费", 59, None, "CNY", 30, 5000, "credit", 'month', [{"code":"deepseek-v4-pro"},{"code":"kimi-k3"},{"code":"glm-5.2"}], ["5,000 Credits/月"], [], "5,000 Credits", "https://taotoken.net/", "入门", "2026-08-01"),
    ("token-taotoken", "加油包", None, "CREDITS", "Credit 计费", 99, None, "CNY", 30, 10000, "credit", 'month', [{"code":"deepseek-v4-pro"},{"code":"kimi-k3"},{"code":"glm-5.2"}], ["10,000 Credits/月", "附加购"], [], "附加购", "https://taotoken.net/", "", "2026-08-01"),
    ("token-tianyi", "8000万", None, "TOKEN", "按 Token 计费", 89, None, "CNY", 30, 80000000, "token", None, [{"code":"glm-5"},{"code":"deepseek-v3.2"}], ["8000万 Tokens/月"], [], "8000万/月", "https://www.ctyun.cn/act/AI/zhuanxiang", "进阶", "2026-08-01"),
    ("token-xiaomi", "Standard", None, "CREDITS", "Credit 计费", 99, None, "CNY", 30, 11000000000, "credit", 'month', [{"code":"mimo-v2.5-pro"},{"code":"mimo-v2.5"}], ["11B Credits/月", "Credit ≠ Token", "首月¥87.12"], [], "11B Credits", "https://platform.xiaomimimo.com/#/token-plan", "进阶", "2026-08-01"),
    # Token 进阶级 (¥101-500)
    ("token-tianyi", "1.8亿", None, "TOKEN", "按 Token 计费", 199, None, "CNY", 30, 180000000, "token", None, [{"code":"glm-5"},{"code":"deepseek-v3.2"}], ["1.8亿 Tokens/月"], [], "1.8亿/月", "https://www.ctyun.cn/act/AI/zhuanxiang", "进阶", "2026-08-01"),
    ("token-taotoken", "Pro", None, "CREDITS", "Credit 计费", 149, None, "CNY", 30, 14000, "credit", 'month', [{"code":"deepseek-v4-pro"},{"code":"kimi-k3"},{"code":"glm-5.2"}], ["14,000 Credits/月"], [], "14,000 Credits", "https://taotoken.net/", "进阶", "2026-08-01"),
    ("token-fangzhou", "Medium", None, "CREDITS", "AFP 积分制", 200, None, "CNY", 30, 100000, "afp", 'month', [{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.6"}], ["100,000 AFP/月"], [], "100,000 AFP/月", "https://www.volcengine.com/docs/82379/2366394?lang=zh", "进阶", "2026-08-01"),
    ("token-xiaomi", "Pro", None, "CREDITS", "Credit 计费", 329, None, "CNY", 30, 38000000000, "credit", 'month', [{"code":"mimo-v2.5-pro"},{"code":"mimo-v2.5"}], ["38B Credits/月", "Credit ≠ Token", "首月¥289.52"], [], "38B Credits", "https://platform.xiaomimimo.com/#/token-plan", "进阶", "2026-08-01"),
    ("token-tianyi", "3.8亿", None, "TOKEN", "按 Token 计费", 399, None, "CNY", 30, 380000000, "token", None, [{"code":"glm-5"},{"code":"deepseek-v3.2"}], ["3.8亿 Tokens/月"], [], "3.8亿/月", "https://www.ctyun.cn/act/AI/zhuanxiang", "进阶", "2026-08-01"),
    # Token 高阶级 (≥ ¥500)
    ("token-aliyun", "标准坐席", None, "CREDITS", "坐席制", 150, None, "CNY", 30, 25000, "credit", 'month', [{"code":"qwen3.8-max-preview"},{"code":"qwen3.7-max"},{"code":"deepseek-v4-pro"},{"code":"glm-5.2"},{"code":"kimi-k2.6"}], ["25,000 Credits/月", "原价¥198·限时10倍加量"], ["推荐"], "限时10倍加量", "https://common-buy.aliyun.com/token-plan", "活动", "2026-08-01"),
    ("token-tencent", "Pro", None, "TOKEN", "按 Token 计费", 299, None, "CNY", 30, 320000000, "token", None, [{"code":"auto"},{"code":"deepseek-v4-flash"},{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.5"},{"code":"hy3"}], ["3.2亿 Tokens/月", "仅限AI工具使用"], [], "3.2亿/月", "https://console.cloud.tencent.cn/tokenhub/", "旗舰", "2026-08-01"),
    ("token-fangzhou", "Large", None, "CREDITS", "AFP 积分制", 500, None, "CNY", 30, 250000, "afp", 'month', [{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.6"}], ["250,000 AFP/月"], [], "250,000 AFP/月", "https://www.volcengine.com/docs/82379/2366394?lang=zh", "旗舰", "2026-08-01"),
    ("token-xiaomi", "Max", None, "CREDITS", "Credit 计费", 659, None, "CNY", 30, 82000000000, "credit", 'month', [{"code":"mimo-v2.5-pro"},{"code":"mimo-v2.5"}], ["82B Credits/月", "Credit ≠ Token", "首月¥579.92"], [], "82B Credits", "https://platform.xiaomimimo.com/#/token-plan", "旗舰", "2026-08-01"),
    ("token-tianyi", "6.8亿", None, "TOKEN", "按 Token 计费", 699, None, "CNY", 30, 680000000, "token", None, [{"code":"glm-5"},{"code":"deepseek-v3.2"}], ["6.8亿 Tokens/月"], [], "6.8亿/月", "https://www.ctyun.cn/act/AI/zhuanxiang", "旗舰", "2026-08-01"),
    ("token-tencent", "Max", None, "TOKEN", "按 Token 计费", 599, None, "CNY", 30, 650000000, "token", None, [{"code":"auto"},{"code":"deepseek-v4-flash"},{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.5"},{"code":"hy3"},{"code":"hy3-preview"}], ["6.5亿 Tokens/月"], [], "6.5亿/月", "https://console.cloud.tencent.cn/tokenhub/", "旗舰", "2026-08-01"),
    ("token-aliyun", "高级坐席", None, "CREDITS", "坐席制", 550, None, "CNY", 30, 100000, "credit", 'month', [{"code":"qwen3.8-max-preview"},{"code":"qwen3.7-max"},{"code":"deepseek-v4-pro"},{"code":"glm-5.2"},{"code":"kimi-k2.6"}], ["100,000 Credits/月", "原价¥698·限时10倍加量"], [], "限时10倍加量", "https://common-buy.aliyun.com/token-plan", "旗舰", "2026-08-01"),
    ("token-aliyun", "尊享坐席", None, "CREDITS", "坐席制", 1398, None, "CNY", 30, 250000, "credit", 'month', [{"code":"qwen3.8-max-preview"},{"code":"qwen3.7-max"},{"code":"deepseek-v4-pro"},{"code":"glm-5.2"},{"code":"kimi-k2.6"}], ["250,000 Credits/月"], [], "250,000 Credits", "https://common-buy.aliyun.com/token-plan", "旗舰", "2026-08-01"),
    ("token-fangzhou", "Max", None, "CREDITS", "AFP 积分制", 1000, None, "CNY", 30, 500000, "afp", 'month', [{"code":"deepseek-v4-pro"},{"code":"glm-5.1"},{"code":"kimi-k2.6"}], ["500,000 AFP/月"], [], "500,000 AFP/月", "https://www.volcengine.com/docs/82379/2366394?lang=zh", "旗舰", "2026-08-01"),
]

def slugify(name):
    """生成稳定干净的 id slug：ASCII 转小写，连续非字母数字归一化为单个 '-'，首尾去除 '-'。
    中文等非 ASCII 字符会被剔除；若结果为空串，由外层构建循环用 'plan' + 序号兜底。"""
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')

def build_billing_note(price, periodDays, billingLabel=""):
    """billingCycles.note：免费档显示"免费"；付费档按周期语义给说明。
    7 天周期要区分「仅周付」（每周可续订的订阅）与「一次性」（限购一次的短效套餐），
    按 billingLabel 判定，避免周付订阅被误标成买断价。"""
    if price == 0:
        return "免费"
    if periodDays == 30:
        return "仅月付"
    if periodDays == 7:
        return "仅周付" if "周付" in billingLabel else "一次性"
    return "按量计费"

def build_usage_window(quotaAmount, quotaUnit, quotaWindow, highlight, benefits):
    """按配额语义生成 usageWindow，优先使用显式 quotaWindow 字段：
    - quotaWindow=="5h"   → fiveHour=quotaAmount
    - quotaWindow=="month" → monthly=quotaAmount
    - quotaWindow=="week"  → weekly=quotaAmount
    - quotaWindow==None    → 不再默认回填 fiveHour，保持 null（显示"待核实"）
    保留原有正则解析作为 fallback（当 quotaWindow 未提供时）。
    token/credit/afp 分支逻辑不变。"""
    text = " ".join(filter(None, [highlight] + list(benefits)))

    def num(m):
        return int(m.group(1).replace(",", ""))

    five, weekly, monthly, totalTokens = None, None, None, None

    # === 优先路径：显式 quotaWindow ===
    if quotaWindow is not None:
        if quotaUnit == "token":
            totalTokens = quotaAmount
        elif quotaUnit in ("credit", "afp"):
            monthly = quotaAmount
        elif quotaWindow == "5h":
            five = quotaAmount
        elif quotaWindow == "week":
            weekly = quotaAmount
        elif quotaWindow == "month":
            monthly = quotaAmount
        return {"fiveHour": five, "weekly": weekly, "monthly": monthly, "totalTokens": totalTokens}

    # === Fallback：正则解析（兼容旧数据或未标注 quotaWindow 的情况）===
    m = re.search(r'(\d[\d,]*)\s*次/5h', text)
    if m:
        five = num(m)
    m = re.search(r'(\d[\d,]*)\s*(?:次|Prompts?|请求)/周', text)
    if m:
        weekly = num(m)
    m = re.search(r'每周\s*(\d[\d,]*)\s*次', text)
    if m and weekly is None:
        weekly = num(m)
    m = re.search(r'(\d[\d,]*)\s*(?:次|Prompts?|请求)/月', text)
    if m:
        monthly = num(m)
    m = re.search(r'每月\s*(\d[\d,]*)\s*次', text)
    if m and monthly is None:
        monthly = num(m)

    if quotaUnit == "token":
        totalTokens = quotaAmount
        monthly = None
    elif quotaUnit in ("credit", "afp"):
        monthly = quotaAmount
    else:
        # Fallback: 无显式窗口标注时仍尝试回退到 5h（仅 fallback 路径）
        if five is None and weekly is None and monthly is None and quotaAmount is not None:
            five = quotaAmount
        elif five is None and quotaAmount is not None and "/5h" in text:
            five = quotaAmount
    return {"fiveHour": five, "weekly": weekly, "monthly": monthly, "totalTokens": totalTokens}

def build_plan(pid, name, tier, billingMode, billingLabel, price, originalPrice, currency, periodDays, quotaAmount, quotaUnit, quotaWindow, models_raw, benefits, tags, highlight, subUrl, badge, asOf):
    prov = next((p for p in PROVIDERS if p["id"] == pid), None)
    if not prov:
        return None
    models = []
    for m in models_raw:
        if isinstance(m, dict):
            models.append(m)
        else:
            models.append({"code": m, "isBonus": False})
    slug = slugify(name)
    plan = {
        "id": pid + (("-" + slug) if slug else ""),
        "providerId": pid,
        "provider": prov["name"],
        "providerType": prov["type"],
        "providerUrl": prov["url"],
        "planName": name,
        "tier": tier,
        "billingMode": billingMode,
        "billingLabel": billingLabel,
        "price": price,
        "originalPrice": originalPrice,
        "currency": currency,
        "periodDays": periodDays,
        "quotaAmount": quotaAmount,
        "quotaUnit": quotaUnit,
        "quotaWindow": quotaWindow,
        "billingCycles": {"monthly": price, "quarterly": None, "annual": None, "note": build_billing_note(price, periodDays, billingLabel)},
        "usageWindow": build_usage_window(quotaAmount, quotaUnit, quotaWindow, highlight, benefits),
        "models": models,
        "benefits": benefits,
        "tags": tags,
        "highlight": highlight,
        "subscribeUrl": subUrl or prov["url"],
        "source": subUrl or prov["url"],
        "sourceType": "manual",
        "asOf": asOf,
        "badge": badge or "",
        "isPlaceholder": False
    }
    return plan

# Build all plans
all_plan_tuples = CODING_PLANS + TOKEN_PLANS
PLANS = []
seen_ids = set()
counter = {}
plan_fallback_counter = {}  # slug 为空（如中文档位名）时用 'plan' + 序号兜底
for t in all_plan_tuples:
    pid = t[0]
    name = t[1]
    prov = next((p for p in PROVIDERS if p["id"] == pid), None)
    if not prov: continue
    plan = build_plan(*t)
    if not plan: continue
    # coding_data.py 里的多窗口额度 / 季年付折算在此合入（tuple 只有单一 quotaWindow）
    _key = (plan["providerId"], plan["planName"])
    if _key in CODING_USAGE:
        plan["usageWindow"].update(CODING_USAGE[_key])
    if _key in CODING_CYCLES:
        plan["billingCycles"].update(CODING_CYCLES[_key])
    base = plan["id"]
    # slug 为空时 plan["id"] == pid，改用 'plan' + 序号兜底，避免尾随/双连字符 id
    if base == pid:
        plan_fallback_counter[pid] = plan_fallback_counter.get(pid, 0) + 1
        base = f"{pid}-plan{plan_fallback_counter[pid]}"
        plan["id"] = base
    # Make unique id（保持去重逻辑，但 base 已是干净 slug，不会再产生 --1 这类 id）
    if base in seen_ids:
        counter[base] = counter.get(base, 0) + 1
        plan["id"] = base + "-" + str(counter[base])
    seen_ids.add(plan["id"])
    PLANS.append(plan)

# 末步：注入编辑点评（REVIEWS 与 _add_reviews.py 共享同一份），单命令即可完整重建数据，
# 不再需要手动补跑第二步（此前漏跑曾导致全部点评丢失）
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("_add_reviews", BASE_DIR / "_add_reviews.py")
_reviews_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_reviews_mod)
_reviews_updated = _reviews_mod.apply_reviews(PROVIDERS)

# Write JSON files（基于脚本所在目录，显式 UTF-8）
with open(BASE_DIR / "providers.json", "w", encoding="utf-8") as f:
    json.dump(PROVIDERS, f, ensure_ascii=False, indent=2)

with open(BASE_DIR / "plans.json", "w", encoding="utf-8") as f:
    json.dump(PLANS, f, ensure_ascii=False, indent=2)

print(f"Generated {len(PROVIDERS)} providers (incl. { _reviews_updated } reviews) and {len(PLANS)} plans")
print(f"  Coding: {sum(1 for p in PROVIDERS if p['category']=='coding')} providers")
print(f"  Token: {sum(1 for p in PROVIDERS if p['category']=='token')} providers")
print(f"  Video: {sum(1 for p in PROVIDERS if p['category']=='video')} providers")
print(f"  Image: {sum(1 for p in PROVIDERS if p['category']=='image')} providers")
print(f"  Audio: {sum(1 for p in PROVIDERS if p['category']=='audio')} providers")
print(f"  Relay: {sum(1 for p in PROVIDERS if p['category']=='relay')} providers")
