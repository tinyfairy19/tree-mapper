# Tree Mapper · Logo 设计包

磨砂玻璃（Glassmorphism / Frosted Glass）风格的标志，概念来自 App 的核心画面：**树冠俯视 + 测绘准星**。

## 概念

| 元素 | 含义 |
| --- | --- |
| 外层圆形玻璃盘 | 单木树冠的垂直投影（App 画布上的那棵树） |
| 内部八瓣叠加 | 林冠枝叶，半透明玻璃相互交叠，重叠处自然提亮 |
| 中心亮珠 | 被测量的目标树（单木定位点） |
| 十字刻度 | 测绘准星，把树钉在样地坐标系上 |
| 磨砂质感 | 半透明填充 + 背后模糊 + 噪点颗粒 + 玻璃高光边 |

玻璃质感由四层叠加实现：背景模糊 → 半透明白色填充 → 斜向反光 + 高光边 → 噪点颗粒（`feTurbulence`）。

## 文件

| 文件 | 尺寸 | 用途 |
| --- | --- | --- |
| `treemapper-icon.svg` | 512×512（圆角 118） | 应用图标、应用商店、favicon 源图 |
| `treemapper-mark.svg` | 512×512 透明底 | 深色 / 图片背景上的标志，透明标记 |
| `treemapper-mark-solid.svg` | 512×512 实底圆徽章 | 任意背景可用：头像、水印、浅色页面 |
| `treemapper-logo.svg` | 600×180 | 横向标志，浅色背景（深绿字标） |
| `treemapper-logo-dark.svg` | 600×180 | 横向标志，深色背景（浅色字标 + 绿色光晕） |
| `preview.html` | — | 浏览器打开即可查看全部版本、尺寸测试与背景适配 |

## 配色

| 名称 | 色值 | 用途 |
| --- | --- | --- |
| 嫩叶 | `#4FBF90` | 背景渐变起点 / 高光 |
| 林冠 | `#2B8459` | 背景渐变中段 |
| 深林 | `#16543B` | 背景渐变中后段 |
| 墨绿 | `#12362A` | 浅色背景下的字标 |
| 薄荷高光 | `#A9F3CE` | 玻璃内部高光、深色背景副标题 |
| 工具栏 | `#2C3E50` | 沿用 App 现有工具栏色 |
| 主色 | `#3498DB` | 沿用 App 现有主色 |

## 使用

### 浏览器预览

直接打开 `design/logo/preview.html`。

### 用作 Android 应用图标

项目内的 `tools/build_android_icons.ps1` 会读取 `treemapper-icon.svg` / `treemapper-mark.svg`，
直接生成并覆盖 `android/app/src/main/res/mipmap-*` 下的启动图标（需要本机有 Chrome 或 Edge）：

```
powershell -ExecutionPolicy Bypass -File tools\build_android_icons.ps1
```

生成内容：

| 文件 | 说明 |
| --- | --- |
| `mipmap-*/ic_launcher.png` | 48/72/96/144/192 px 方形图标（沿用 SVG 的圆角） |
| `mipmap-*/ic_launcher_round.png` | 同上，裁成圆形 |
| `mipmap-*/ic_launcher_foreground.png` | 自适应图标前景（透明底标记，约占 108dp 画布的 62%） |

自适应图标的背景由 `res/drawable/ic_launcher_background.xml` 提供（与图标同源的绿色渐变），
`res/mipmap-anydpi-v26/ic_launcher.xml`、`ic_launcher_round.xml` 组合前景与背景。

也可以改用 Capacitor 官方工具：

```
npm i -D @capacitor/assets
npx capacitor-assets generate --android
```

工具约定：把图片放到项目根目录 `assets/icon-only.png`（1024×1024）、
`assets/icon-foreground.png`、`assets/icon-background.png`（自适应图标），
然后再执行上面的命令。

### 在 App 界面中使用

工具栏是深色 `#2C3E50`，直接使用透明版 `treemapper-mark.svg` 效果最好（玻璃会透出工具栏底色）。
放在浅色页面上时改用 `treemapper-mark-solid.svg`。

## 注意事项

- 字标使用 `Segoe UI Semibold` + `textLength` 锁定排版宽度，因此不同机器上版式一致但字形可能略有差异。**如需印刷或正式对外交付，请在 Illustrator / Inkscape 中把文字转为轮廓路径。**
- 三个标记文件内部都用了 `feTurbulence` 颗粒与 `feGaussianBlur`，渲染引擎需要支持 SVG 滤镜（浏览器、Android WebView、iOS WebView、Inkscape、Chrome 均支持；部分简易 SVG 渲染器可能不支持）。
- 小于 32px 时颗粒与细高光边会消失，图标仍保持可辨识（见 `preview.html` 的尺寸测试）。
