# 奶蛙金雪 · Milky Frog Golden Snow

敲下祝福，字和奶蛙会排成一棵树。拖动树冠换个角度，按回车让字开花，再按一次还原。点月亮听一声笑，点播放键循环播放笑声版圣诞曲。音乐默认关闭。

![横屏实机画面](preview.png)

## 本地打开

下载后双击 `index.html` 就能离线使用。网页不依赖后端、API 密钥或 npm。

## 复制给 AI 的部署指令

```text
请把 https://github.com/gotocx/milky-frog-golden-snow.git 克隆到新目录，进入仓库，阅读 NOTICE.md 并用 Python 3 运行 python build.py。检查 git diff --exit-code -- index.html，确认重建结果一致。用 python -m http.server 8080 --bind 127.0.0.1 --directory dist 预览，验证中文输入、回车开花和还原、四个图形键、音乐开关及手机竖屏。如果我已指定并授权静态托管平台，且确认素材可用，请将 dist 目录内容部署到该平台的新站点，保留许可文件。不要覆盖已有站点或修改上游仓库。访问线上链接复测，返回网址、提交号和测试结果。缺少授权时保留本地预览并告诉我还缺什么。
```

## 修改与重建

编辑 `src/template.html` 中的页面、样式和交互。替换 `assets/` 素材时保留同名文件和格式。运行以下命令重新生成根目录的单文件网页和发布目录。只需要 Python 3.8 或以上版本的标准库。

```sh
python build.py
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

浏览器访问 http://127.0.0.1:8080/ 。部署时以 `dist/` 为站点根目录。

原创代码采用 [MIT](LICENSE)。角色图、录音和字体的使用范围见 [素材说明](NOTICE.md)。
