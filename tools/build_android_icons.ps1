<#
.SYNOPSIS
    用 design/logo 中的 SVG 生成 Android 启动图标（mipmap-* 与自适应图标前景）。

.DESCRIPTION
    - 用本机 Chrome/Edge 无头模式把 SVG 渲染成 PNG（保留透明通道）。
    - 用 System.Drawing 降采样到各密度，并生成圆形版本与自适应图标前景。
    - 需要重新设计图标时：先运行 design/logo/build_logo.py，再运行本脚本。

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File tools\build_android_icons.ps1
#>
param(
    [string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot),
    [string]$Browser = ''
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

if (-not $Browser) {
    $candidates = @(
        'C:\Program Files\Google\Chrome\Application\chrome.exe',
        'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
        'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
    )
    $Browser = $candidates | Where-Object { Test-Path $_ } | Select-Object -First 1
}
if (-not $Browser) { throw '未找到 Chrome 或 Edge，可用 -Browser 指定可执行文件路径。' }

$logoSvg = Join-Path $ProjectRoot 'design\logo\treemapper-icon.svg'
$markSvg = Join-Path $ProjectRoot 'design\logo\treemapper-mark.svg'
$resDir = Join-Path $ProjectRoot 'android\app\src\main\res'
foreach ($p in @($logoSvg, $markSvg, $resDir)) {
    if (-not (Test-Path $p)) { throw "找不到路径: $p" }
}

# 自适应图标：前景图形高度约占 108dp 画布的 62%（安全区 66dp 以内）。
$ForegroundScale = 0.79

$work = Join-Path ([System.IO.Path]::GetTempPath()) ('tm_icons_' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null

function New-Canvas([int]$w, [int]$h) {
    return New-Object System.Drawing.Bitmap($w, $h, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
}

function Get-HiQualityGraphics($bmp) {
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
    $g.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    return $g
}

function Render-Svg([string]$svgPath, [int]$size, [string]$outPng) {
    $svgUri = 'file:///' + ($svgPath -replace '\\', '/')
    $html = "<!DOCTYPE html><html><head><meta charset='utf-8'><style>html,body{margin:0;padding:0;background:transparent;overflow:hidden}img{display:block;width:${size}px;height:${size}px}</style></head><body><img src='$svgUri'></body></html>"
    $htmlPath = Join-Path $work ('render' + $size + '.html')
    [System.IO.File]::WriteAllText($htmlPath, $html, (New-Object System.Text.UTF8Encoding($false)))
    $htmlUri = 'file:///' + ($htmlPath -replace '\\', '/')

    # 用 Start-Process 独立启动，避免复用已在运行的浏览器实例；输出重定向到文件，
    # 因为直接丢弃 Chrome 的 stderr 会导致截图不生成。
    $argList = @(
        '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
        '--no-first-run', '--no-default-browser-check', "--user-data-dir=$work\profile",
        '--default-background-color=00000000', "--window-size=$size,$size",
        "--screenshot=$outPng", $htmlUri
    )
    $errLog = Join-Path $work ('render' + $size + '.err.txt')
    $outLog = Join-Path $work ('render' + $size + '.out.txt')
    $proc = Start-Process -FilePath $Browser -ArgumentList $argList -NoNewWindow -Wait -PassThru `
        -RedirectStandardError $errLog -RedirectStandardOutput $outLog
    if (-not (Test-Path $outPng)) {
        $detail = ''
        if (Test-Path $errLog) { $detail = Get-Content $errLog -Raw -ErrorAction SilentlyContinue }
        throw "渲染失败: $svgPath (exit=$($proc.ExitCode)) $detail"
    }
    return $outPng
}

function Save-Scaled($srcBitmap, [int]$size, [string]$path) {
    $bmp = New-Canvas $size $size
    $g = Get-HiQualityGraphics $bmp
    $g.DrawImage($srcBitmap, (New-Object System.Drawing.Rectangle(0, 0, $size, $size)))
    $g.Dispose()
    $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
}

try {
    $iconPng = Render-Svg $logoSvg 1024 (Join-Path $work 'icon1024.png')
    $markPng = Render-Svg $markSvg 1080 (Join-Path $work 'mark1080.png')

    $icon = [System.Drawing.Bitmap]::FromFile($iconPng)
    $mark = [System.Drawing.Bitmap]::FromFile($markPng)

    # 圆形图标：先在高分辨率上裁剪，再降采样，边缘更平滑。
    $roundBase = New-Canvas 1024 1024
    $g = Get-HiQualityGraphics $roundBase
    $clip = New-Object System.Drawing.Drawing2D.GraphicsPath
    $clip.AddEllipse(0, 0, 1024, 1024)
    $g.SetClip($clip)
    $g.DrawImage($icon, (New-Object System.Drawing.Rectangle(0, 0, 1024, 1024)))
    $g.Dispose()

    # 自适应图标前景：透明底标记，居中。
    $fgBase = New-Canvas 1080 1080
    $g = Get-HiQualityGraphics $fgBase
    $markSize = [int](1080 * $ForegroundScale)
    $offset = [int]((1080 - $markSize) / 2)
    $g.DrawImage($mark, (New-Object System.Drawing.Rectangle($offset, $offset, $markSize, $markSize)))
    $g.Dispose()

    # 48/72/96/144/192 对应 mdpi~xxxhdpi；前景按 108dp 的 2.25 倍密度输出。
    $densities = @{ 'mdpi' = 48; 'hdpi' = 72; 'xhdpi' = 96; 'xxhdpi' = 144; 'xxxhdpi' = 192 }
    foreach ($name in $densities.Keys) {
        $size = $densities[$name]
        $dir = Join-Path $resDir "mipmap-$name"
        Save-Scaled $icon $size (Join-Path $dir 'ic_launcher.png')
        Save-Scaled $roundBase $size (Join-Path $dir 'ic_launcher_round.png')
        Save-Scaled $fgBase ([int]($size * 2.25)) (Join-Path $dir 'ic_launcher_foreground.png')
        Write-Host ("{0,-8} icon={1}px foreground={2}px" -f $name, $size, [int]($size * 2.25))
    }

    $roundBase.Dispose(); $fgBase.Dispose(); $icon.Dispose(); $mark.Dispose()
    Write-Host 'Android 启动图标已更新。'
}
finally {
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}
