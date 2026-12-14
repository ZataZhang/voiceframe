# Voiceframe 在 Windows 上使用

将解压后的 `voiceframe` 文件夹复制到 `%USERPROFILE%\.codex\skills` 下即可作为本机 Skill 使用。已有同名目录时，先对比并保留本地改动。也可以直接在包含 SKILL.md 的目录打开 PowerShell，运行下列命令。源代码仓库内对应目录为 `skills\voiceframe`。

## 创建项目并播放节奏预览

准备 Python 3。若使用 `python` 启动 Python 3，请将命令里的 `py -3` 换成 `python`。

```powershell
py -3 -X utf8 .\scripts\init_project.py my-video --style tech-suspense
$project = Join-Path $HOME 'Videos\voiceframe\projects\my-video'
py -3 -X utf8 "$project\preview.py"
Start-Process -FilePath "$project\preview.html"
```

点击播放试听。编辑 SCRIPT.md 后重新运行预览命令。预览只生成节奏画面和音效，不合成旁白。请将 preview.html 与 suspense.wav 放在同一个目录。普通项目可省略风格选项，此时不生成预览脚本。

## 私人空间

直接传项目名时，在用户主目录内使用固定的 `Videos\voiceframe` 路径。它包含 projects、shared\video-assets 和 exports。视频库已迁到其他盘时，请显式指定目标项目路径，例如下列命令。

```powershell
py -3 -X utf8 .\scripts\init_project.py 'D:\视频制作\voiceframe\projects\demo' --style tech-suspense
```

指定路径只创建该项目。已有项目不会被覆盖。跨机器复制素材、字体和成片时请复制真实文件。Mac 专用脚本中的绝对路径、系统字体、虚拟环境及 Shell 命令需要单独适配。正式配音和导出依所选流程配置百炼 CLI、FFmpeg、FFprobe 等工具。
