# 重试之前

创建日期 2026-12-14

KedaCode EP02 开场试片 · 29.5 秒 · 1920 × 1080 · 中文旁白与字幕 · 百炼许南川配音

[![没有确认。光标停在重新提交按钮上。点击查看样片](poster.jpg)](demo.mp4)

[观看或下载 MP4](demo.mp4) · [口播与时间点](SCRIPT.md) · [分镜全图](preview.jpg) · [风格指南](../../skills/voiceframe/references/tech-suspense.md)

第一次看请打开声音。听到“现在，敢再点一次吗？”时，先想想自己会怎么选。

<details>
<summary>看完再展开 · 这次重试发生了什么？</summary>

这段故事取材于 [KedaCode 的隔离实验](https://github.com/ZataZhang/keda/blob/619efa723e8b482661de9f838c9e2bb8ff0d77a7/tasks/evidence/P1-FEAT-20261126-214529-configurable-durable-workflows/final/rv3-duplicate.txt)。实验故意重复创建审查请求，远端有两份，本地只记下一次。对照[正常恢复的记录](https://github.com/ZataZhang/keda/blob/619efa723e8b482661de9f838c9e2bb8ff0d77a7/tasks/evidence/P1-FEAT-20261126-214529-configurable-durable-workflows/final/rv3-negative.txt)，远端只有一份。片中按钮、收件箱和消息轨迹均为演绎。

| 时间 | 观众看到什么 | 剪辑时怎么处理 |
| --- | --- | --- |
| 0–4.6 秒 | 请求发出，确认中断 | 先跟随消息移动，在返回途中切断轨迹。 |
| 4.6–10.4 秒 | 光标停在提交按钮上 | 心跳加快。点击前撤掉底音，让观众有时间做决定。 |
| 10.4–15 秒 | 本地记录只有一次 | 用一个大号 01 占住画面，暂时只给这一条证据。 |
| 15–16.7 秒 | 同事看到了两份请求 | 第二份请求、字幕“有两份”和低频重音同时出现。 |
| 16.7–26.5 秒 | 第一份已经送达，丢的是确认 | 放慢返回路径，解释本地和远端为什么不一致。 |
| 26.5–29.5 秒 | 片名出现 | 带着“哪一步绝不能重来”进入技术讲解。 |

![从提交到片名的 15 个关键画面](preview.jpg)

</details>

## 换成自己的故事

可以直接对装有 Voiceframe 的助手说：

> 用科技悬疑风格讲一次数据迁移。先让观众判断，两个库的总行数一样，能不能关掉旧库？等他做了决定，再让画面揭晓一条重复、一条丢失。最后打开逐行比对结果。

也可以在仓库根目录创建自己的项目。

**macOS**

```bash
python3 skills/voiceframe/scripts/init_project.py my-video --style tech-suspense
python3 ~/Movies/voiceframe/projects/my-video/preview.py
```

**Windows PowerShell**

```powershell
py -3 -X utf8 .\skills\voiceframe\scripts\init_project.py my-video --style tech-suspense
py -3 -X utf8 "$HOME\Videos\voiceframe\projects\my-video\preview.py"
```

打开新项目中的 `preview.html`，点击播放。修改项目里的 [SCRIPT.md 模板](../../skills/voiceframe/assets/styles/tech-suspense/SCRIPT.md) 后重跑第二条命令。把答案单独放在揭晓镜头里，检查上一镜的字幕有没有提前说出来。

预览只含文字和音效，使用 Python 3 标准库即可生成。上方 MP4 另有旁白、动态图形和剪辑。[制作流程](../../docs/usage.md) · [返回案例目录](../README.md)
