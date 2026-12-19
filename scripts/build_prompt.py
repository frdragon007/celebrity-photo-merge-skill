#!/usr/bin/env python3
"""Build a copy-paste prompt for an AI celebrity same-frame keepsake image."""

import argparse

SCENES = {
    "concert-backstage": ("演唱会后台", "舞台侧幕和灯光架前", "肩并肩站立，一人竖大拇指", "暖色舞台侧光"),
    "red-carpet": ("红毯现场", "媒体背景墙前，背景文字虚化", "并排面对镜头", "正面闪光灯"),
    "premiere": ("电影首映礼", "电影海报墙前，海报文字虚化", "并排站立微笑", "柔和正面光"),
    "magazine": ("杂志封面摄影棚", "纯色背景", "一前一后错落站位", "影棚柔光箱"),
    "birthday": ("生日派对", "气球和蛋糕桌旁", "站在蛋糕两侧", "暖色室内光"),
    "cafe": ("咖啡店", "窗边座位旁", "并排站立", "窗边自然光"),
    "airport": ("机场到达大厅", "指示牌虚化的背景前", "并排站立挥手", "明亮顶光"),
    "courtside": ("篮球场边", "球场边线旁，观众席虚化", "并排站立", "体育馆顶光"),
    "awards": ("颁奖典礼舞台", "金色舞台背景前", "并排站立，一人拿奖杯", "舞台聚光"),
    "travel": ("旅行打卡地", "城市地标前", "并排站立比耶", "白天自然光"),
    "studio": ("录音棚", "调音台和隔音墙旁", "并排站立，耳机挂脖", "暖色室内光"),
    "film": ("复古街道", "老建筑和街道背景", "自然并排站立", "午后阳光，胶片色调"),
}

STYLES = {
    "realistic": "真实照片风格，像朋友用手机在现场拍的合影，自然皮肤质感",
    "poster": "海报风格，构图有层次，画面上方留出标题区",
    "social": "社交头像风格，半身近景，人物占画面主体",
}


def build(scene: str, style: str) -> str:
    name, background, pose, light = SCENES[scene]
    return (
        f"把图一的本人和图二的明星合成到同一张照片里，场景是{name}，{background}。"
        f"两人{pose}，友好自然，不做亲密或情侣姿势。"
        "严格保留两个人的脸型、五官、发型和个人特征，不要美颜到认不出来，不要换脸成其他人。"
        "两人头身比例、眼线高度、透视一致，站在同一地面，有一致的接触阴影。"
        f"统一光线：{light}，两人脸上的光源方向、色温、清晰度和噪点一致，背景景深自然。"
        "手部和手指完整自然，遮挡关系正确，不多出其他人，背景不出现可读文字、假品牌和假 Logo。"
        f"{STYLES[style]}。竖版构图，高清。"
        "这是 AI 生成的同框纪念照，不暗示真实见面、代言或任何关系。"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=sorted(SCENES), default="concert-backstage")
    parser.add_argument("--style", choices=sorted(STYLES), default="realistic")
    parser.add_argument("--list-scenes", action="store_true")
    args = parser.parse_args()

    if args.list_scenes:
        for key, (name, *_rest) in SCENES.items():
            print(f"{key}: {name}")
        return 0

    print(build(args.scene, args.style))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
