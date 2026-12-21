# 《同框》Celebrity Photo Merge Skill

## 适合场景
粉丝纪念照、演唱会/红毯/发布会同框、头像壁纸封面。不冒充真实合影，不做代言带货和亲密暧昧合成。

## 怎么安装
```bash
git clone https://github.com/frdragon007/celebrity-photo-merge-skill.git
python3 scripts/build_prompt.py --list-scenes
```

## 示例输出
> 用《同框》Skill，把我和这张明星照合成演唱会后台合影，三版各一张。

或 `python3 scripts/build_prompt.py --scene concert-backstage` 输出中文提示词。

[示例图位置：三版同框对照，待补真实图]

---

把一张个人照片和一张明星照片，合成一张 **AI 同框纪念照**。

它不是普通换脸工具。它固化了一套完整流程：输入照片检查、身份保留、场景选择、比例与光线统一、三版交付、质检重做，以及发布文案和 AI 生成标注。

## 一次交付什么

1. **真实合影版**：演唱会后台、红毯、发布会、咖啡店偶遇等
2. **海报版**：电影海报、演唱会海报、杂志封面
3. **社交版**：头像、朋友圈图、抖音封面、手机壁纸

每版同时交付生成提示词，另附社交文案、封面标题和带“AI 生成”标注的发布版。

## 内置场景

演唱会后台、红毯、电影首映礼、杂志封面、生日派对、咖啡店偶遇、机场接机、篮球场边、颁奖典礼、旅行打卡、录音棚、复古胶片。

## 使用方式

把本仓库放入 Agent Skills 目录，或把 `SKILL.md` 作为系统提示的一部分加载，然后上传两张照片并直接说：

> 用《同框》Skill，把我和这张明星照合成演唱会后台合影。真实合影版、海报版、社交版各一张，提示词和文案一起给我。

照片建议：脸部清晰、正面或三分之二侧面、光线均匀、不要戴墨镜、不要过度美颜。

## 生成提示词（不用 AI Agent 也能用）

```bash
python3 scripts/build_prompt.py --scene concert-backstage
python3 scripts/build_prompt.py --scene red-carpet --style poster
python3 scripts/build_prompt.py --list-scenes
```

脚本会输出可直接粘贴到图片生成工具的中文提示词，包含身份保留、比例、光线、质检和 AI 标注要求。

## 质检标准

- 两张脸都不能漂移、不能变成另一个人
- 头身比例、眼线、透视和地面接触一致
- 光源方向、色温、清晰度、噪点统一
- 手指、胳膊、遮挡关系自然，不穿模
- 不多出陌生人，不出现乱码文字和假 Logo
- 不合格自动重做，不交付废图

## 使用边界

- 只做娱乐性 AI 同框纪念照，不冒充真实合影
- 不做明星代言、广告、带货图，不暗示明星推荐产品
- 不做亲密、暧昧、婚礼或情侣关系暗示图
- 不合成未成年人
- 普通人的照片必须有本人同意
- 公开发布时标注 AI 生成
- 商业使用前自行确认肖像权和平台规则，详见 `references/safety-and-rights.md`

## 文件结构

```text
.
├── SKILL.md
├── skill.yaml
├── references/
│   ├── scenes.md
│   └── safety-and-rights.md
├── templates/
│   └── delivery-package.md
├── examples/
│   └── example-request.md
└── scripts/
    └── build_prompt.py
```

## License

MIT
