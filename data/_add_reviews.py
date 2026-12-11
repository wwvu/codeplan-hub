#!/usr/bin/env python3
"""给 providers.json 添加 AIPlanHub 的点评(review)数据"""
import json
from pathlib import Path

# 基于脚本所在目录（data/）读写，不依赖 CWD
BASE_DIR = Path(__file__).resolve().parent
PROVIDERS_PATH = BASE_DIR / "providers.json"

REVIEWS = {
    # === Coding 平台 ===
    "coding-chatgpt": "OpenAI 官方，Plus $20 / Business $25（原 Team），GPT-5.4/Codex/Image-2 全覆盖；卡片直达 chatgpt.com 官方定价页",
    "coding-sensenova": "SenseNova 6.8 Flash-Lite 免费公测，60,000 积分/5h + 600,000/周，免费额度全场第一",
    "coding-zhipu": "⚠️ 积分制：Lite ¥118 / Pro ¥538 / Max ¥1078，季付 8 折、年付 7 折；GLM-5.4 抵扣 4.6/1.1/16，非高峰 5 折",
    "coding-wenming": "GLM-5.3 按次四档 ¥45/125/249/429，赠 DeepSeek-V4-Flash-0731 2000 次，并发 2",
    "coding-bytedance": "⚠️ 双层计费不透明；Auto 叠加 GLM/Kimi/Doubao/DS 共 16 款，Lite/Pro 首月 ¥9.9/¥49.9",
    "coding-charm": "⚠️ 改版后积分缩水约 7 倍：$20 从每天 250 积分变成每周 250；Shred 五档 + Bundle 三档，$10 起",
    "coding-meituan": "美团免费 AI IDE（类 Cursor），Agent 编码/Tab 补全/Browser 预览都有，需下载客户端",
    "coding-kimi": "五档 Go/Plus/Pro/Max/Ultra（原 Andante 系改名）；Go 不含 Kimi Code，Plus 起取消周限额，¥49-1,399",
    "coding-aliyun": "Qwen3.7-Plus 等 6 款，Pro 固定 ¥200/月、90,000 次/月，每日 09:30 限量补货",
    "coding-lanyun": "仅 MiniMax-M2.5/Step-3.5-Flash/GLM-5.1 三款；¥49/149/469，季 9 折年 8 折，高峰期限流",
    "coding-tencent": "⚠️ 仅剩 Auto 黑箱（GLM-5 已于 10.15 从文档移除），Lite ¥40 / Pro ¥200 当前售罄",
    "coding-iflytek": "Spark X2 Agent + GLM/DeepSeek/Kimi 等 19 款，高效版 ¥199、速通版 ¥999 首购 ¥699；调用偏慢",
    "coding-jieyue": "Step-5 领衔 10 款（含语音全家桶），Credit 月池四档 ¥49-699，不按 5h 扣额",
    "coding-kuaishou": "自研 KAT-Coder-Pro V1/V2/V2.5 三款，按 Prompts 计费四档 ¥29-350，禁止 API",
    "coding-ollama": "按 token 计费、单价全公开；Free/Pro $20/Max $100/Team $500，云模型 21 款",
    "coding-atomcode": "昇腾社区官方，三档限时免费，Lite 体验版每日 2,000 名额；Qwen4/GLM-5.3-Flash/Lumen 系",
    "coding-zai": "⚠️ 仅 GLM-5.4/5.3/5.3-Flash 三款，$18/$80/$168，季 8 折年 7 折，比国内版还贵",
    "coding-minimax": "M3.1-Flash 单模型，Go ¥49 / Explore ¥119 / Build ¥469（年付 ¥490/1,190/4,690），首月 5 折",
    "coding-liantong": "DeepSeek-V4 全系 + MiniMax/Kimi/Qwen 共 9 款，¥40/200；工具调用有问题、默认关思考，GLM-5.1 高峰 429",
    "coding-taotoken": "GLM-5.3-Flash + DS-V4-Flash 双 Flash 三档 ¥39/129/338（季付 117/297/897），明文禁止智能体",
    "coding-yidong": "MiniMax-M2.5 单模型，Lite ¥40 首月 ¥7.9 / Pro ¥200 首月 ¥39.9；Coding Plan 禁止 API",
    "coding-supercomp": "MiniMax-M2.5 + Qwen3-235B，Lite ¥20 / Pro ¥100，全站最低价但模型较老",
    "coding-youyun": "UCloud 旗下，12 款模型按 1-3x 倍率抵扣，六档 ¥49-999（300~6,000 次/5h）",
    "coding-openstarry": "体验 ¥5 / 星序 ¥9.9 / 星创 ¥49.9 / 自选 ¥12 起；结构多次翻转，评分最低",
    "coding-opencode": "46 款开源模型，Go $10 / Go Plus $40 / Go Teams $20/席；$60/月滚动额度，模型面同价位最广",
    "coding-xkiro": "⚠️ 143 款目录、43 款免费；六档 $0-250，Pro $5 起；用户反馈多数模型降智/暗中路由，GLM 已回归但谨慎",
    "coding-wmai": "23 款模型按官方 API 价 1× 直用，$6/12/24/60/120 六档；免费档日送 qwen3.8-27B，双窗口滚动",
    "coding-opendesign": "Coding/Design 双线四档 $10-200，月额度 $220-$1,410 按工作空间共享；旗舰池 21 款但 Go 一款不给",
    "coding-commandcode": "闭源旗舰覆盖全，$1 起七档；GOAT $10 换 $100 额度；有首字慢、扣费对不上的反馈",
    "discontinued-baidu": "⚠️ 经典 Coding Plan 2026-06-25 停止续费、7 月迁移至 Token Plan 个人版；已购用户服务周期内不受影响",
    "discontinued-jdcloud": "⚠️ Coding Plan 已于 2026.07.29 停止新购、续费及升级；已购套餐有效期内可用，历史套餐见站内「已下架」页面",

    # === Token 平台 ===
    "token-chatgpt": "OpenAI 官方 Token 方案，GPT-5.4/Image-2/Codex，¥28.8/月，暂时售罄",
    "token-opencode": "OpenCode Go，GLM-5.2/GPT-5.6-Luna/DeepSeek-V4-Pro/Kimi-K2.6 等 17 款，$10/月起",
    "token-aliyun": "按坐席订阅，qwen3.8-max/Qwen3.7-Max/DeepSeek-V4-Pro/GLM-5.2/Kimi-K2.6，Credits 统一计量，不支持退款；标准坐席 ¥150 限时 10 倍加量，尊享坐席 ¥1,398",
    "token-taotoken": "DeepSeek-V4-Pro/Kimi-K3/GLM-5.2，¥59 起按 Credits 计费，三档含加油包",
    "token-fangzhou": "AFP 积分制，覆盖文本/向量/图像/视频与联网搜索 Harness，兼容编程和 Agent 工具，¥40 起四档",
    "token-tencent": "⚠️ 仅限 AI 工具（Cursor/Claude Code 等）使用，禁止 API 调用（违者封禁）；暂不支持多模态；8 档方案 ¥28 起，但无公开用量计算器透明度差",
    "token-tianyi": "⚠️ 高阶 GLM 模型在高峰期按 3 倍、非高峰期按 2 倍抵扣额度，实际可用量明显低于表面档位；当前页面长期显示售罄/补货",
    "token-alaya": "Alaya Code，GLM-5.2/GLM-5.1/DeepSeek-V4-Flash，¥199 起三档",
    "token-xiaomi": "⚠️ Credit ≠ Token！MiMo-V2.5-Pro 输入/输出按 300/600 Credits 抵扣，属于 Token Plan 不进入 Coding 请求数表；¥39 起四档",

    # === Video 平台 ===
    "video-kling": "快手可灵 Kling 3.0 Omni，国产视频生成标杆，五档含免费",
    "video-vidu": "Vidu 视频生成，四档含免费，效果好但额度消耗快",
    "video-hailuo": "海螺AI，Hailuo 2.3/Seedance 2.0 双引擎，年付 ¥55/月起",
    "video-paivideo": "PixVerse 平台，五档含免费",
    "video-jimeng": "字节即梦，Seedance 2.0/2.0 Mini 双引擎，季度首购价优惠",
    "video-tongyi": "阿里通义万相 2.6，三档含免费",
    "video-runninghub": "云端 ComfyUI 工作流平台，10 档方案，团队优惠/进阶版月价下调",
    "video-hunyuan": "腾讯混元视频 API，四档方案",

    # === Image 平台 ===
    "image-jimeng": "字节即梦 Seedance 2.0，¥69/月起四档",
    "image-midjourney": "MJ V7，$10/月起（≈¥70），Cloudflare 拦截严重但 Zendesk API 可确认价格",
    "image-liblib": "Liblib AI，WebUI/ComfyUI/Kling/Seedream 多引擎，年付 ¥429/年起，新增 Seedance 2.5 预售限时赠送",
    "image-tongyi": "阿里通义万相 2.6，¥72/月起三档",
    "image-runninghub": "云端 ComfyUI 工作流平台",
    "image-duiyou": "堆友，国风/设计风格，年付 ¥399/年起",

    # === Audio 平台 ===
    "audio-suno": "Suno v5.5 AI 音乐生成，三档含免费，口碑最好的 AI 音乐平台",
    "audio-udio": "Udio AI 音乐生成，三档含免费",
    "audio-acestudio": "Ace Studio AI 歌声合成，年付制",
    "audio-hailuo": "海螺AI，Music 2.6/Speech 2.8 双引擎，五档含免费",

    # === 中转站 ===
    "relay-mirage": "gpt-5.4/deepseek-v4-pro/gemini-2.5-flash/agnes-2.0-flash 等 37 款模型，按量充值半公益中转站，基于 New API 统一协议，pay.ldxp.cn 充值",
}

def apply_reviews(providers):
    """把 REVIEWS 注入 providers 列表（原地修改），返回注入条数。
    被 _generate_data.py 复用：单命令即可重建含点评的完整数据。"""
    updated = 0
    for p in providers:
        if p['id'] in REVIEWS:
            p['review'] = REVIEWS[p['id']]
            updated += 1
        else:
            p['review'] = ''  # 空字符串表示无特殊点评
    return updated

if __name__ == "__main__":
    with open(PROVIDERS_PATH, 'r', encoding='utf-8') as f:
        providers = json.load(f)
    updated = apply_reviews(providers)
    with open(PROVIDERS_PATH, 'w', encoding='utf-8') as f:
        json.dump(providers, f, ensure_ascii=False, indent=2)
    print(f'Updated {updated}/{len(providers)} providers with review data')
    print('Done.')
