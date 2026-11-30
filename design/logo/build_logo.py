# -*- coding: utf-8 -*-
"""
Tree Mapper — 磨砂玻璃 Logo 生成器
=================================
概念：中间一棵树（树冠 + 树干），上方悬浮一枚定位针（map pin）。
      整体用磨砂玻璃表现：半透明填充 + 背后模糊 + 噪点颗粒 + 玻璃高光边。

用法（Windows）:
    & "D:\\Anaconda\\envs\\nicenv\\python.exe" "design\\logo\\build_logo.py"

输出:
    treemapper-icon.svg          512×512 圆角方形应用图标
    treemapper-mark.svg          512×512 透明底磨砂玻璃标记
    treemapper-mark-solid.svg    512×512 实底圆形徽章
    treemapper-logo.svg          600×180 横向标志（浅色背景）
    treemapper-logo-dark.svg     600×180 横向标志（深色背景）

本脚本是这 5 个 SVG 的唯一来源，改几何/配色请改这里再重新运行。
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent

# ============================================================
# 几何参数（512 × 512 画布）
# ============================================================

# 定位针：头部圆心 (256,116) r=48，针尖 (256,192)
PIN_PATH = "M256 192 C236 160 208 136 208 116 A48 48 0 0 1 304 116 C304 136 276 160 256 192 Z"
PIN_HOLE = "M238 116 A18 18 0 1 1 274 116 A18 18 0 1 1 238 116 Z"
PIN_FULL = PIN_PATH + " " + PIN_HOLE          # fill-rule=evenodd 时中心镂空

# 树冠：圆心 (256,306) r=94
CROWN_CX, CROWN_CY, CROWN_R = 256.0, 306.0, 94.0
CROWN_CLIP_R = 92.0

# 树冠内部枝叶：6 瓣，环半径 50，瓣半径 42
LOBE_R = 42.0
LOBES = [
    (256.0, 256.0), (299.3, 281.0), (299.3, 331.0),
    (256.0, 356.0), (212.7, 331.0), (212.7, 281.0),
]

# 树干：上窄下宽，底部半圆
TRUNK = "M245 384 h22 l4 52 a15 15 0 0 1 -30 0 z"

# 整体略微上移，视觉重心居中
GLYPH_SHIFT = "translate(0 -4)"

FONT = "'Segoe UI Semibold','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"

# ============================================================
# 零件
# ============================================================


def defs(p: str) -> str:
    """所有 SVG 共用的渐变 / 滤镜 / 裁剪路径。p = id 前缀。"""
    return f"""  <defs>
    <!-- ===== 背景 ===== -->
    <linearGradient id="{p}Bg" x1="4%" y1="-8%" x2="96%" y2="108%">
      <stop offset="0" stop-color="#4fbf90"/>
      <stop offset="30%" stop-color="#2b8459"/>
      <stop offset="66%" stop-color="#16543b"/>
      <stop offset="1" stop-color="#092019"/>
    </linearGradient>
    <radialGradient id="{p}Spot" cx="22%" cy="8%" r="84%">
      <stop offset="0" stop-color="#eafff4" stop-opacity=".55"/>
      <stop offset="36%" stop-color="#9df5cb" stop-opacity=".14"/>
      <stop offset="1" stop-color="#9df5cb" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}Vig" cx="50%" cy="44%" r="76%">
      <stop offset="46%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="1" stop-color="#00120c" stop-opacity=".46"/>
    </radialGradient>

    <!-- ===== 玻璃 ===== -->
    <linearGradient id="{p}Rim" x1="6%" y1="0%" x2="64%" y2="100%">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".95"/>
      <stop offset="40%" stop-color="#ffffff" stop-opacity=".24"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".06"/>
    </linearGradient>
    <linearGradient id="{p}Glass" x1="18%" y1="-12%" x2="86%" y2="112%">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".32"/>
      <stop offset="48%" stop-color="#ffffff" stop-opacity=".14"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".07"/>
    </linearGradient>
    <radialGradient id="{p}Crown" cx="32%" cy="18%" r="88%">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".32"/>
      <stop offset="56%" stop-color="#ffffff" stop-opacity=".13"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".06"/>
    </radialGradient>
    <radialGradient id="{p}Halo" cx="50%" cy="50%" r="50%">
      <stop offset="52%" stop-color="#ffffff" stop-opacity=".28"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>

    <!-- ===== 滤镜 ===== -->
    <filter id="{p}BlurXl" x="-45%" y="-45%" width="190%" height="190%">
      <feGaussianBlur stdDeviation="30"/>
    </filter>
    <filter id="{p}BlurMd" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="16"/>
    </filter>
    <filter id="{p}BlurSm" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
    <filter id="{p}Glow" x="-200%" y="-200%" width="500%" height="500%">
      <feGaussianBlur stdDeviation="16"/>
    </filter>
    <!-- 磨砂颗粒 -->
    <filter id="{p}Frost" x="-4%" y="-4%" width="108%" height="108%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="4" stitchTiles="stitch" result="n"/>
      <feColorMatrix in="n" type="saturate" values="0" result="g"/>
      <feComponentTransfer in="g" result="g2">
        <feFuncA type="linear" slope=".62" intercept="-.10"/>
      </feComponentTransfer>
      <feComposite in="g2" in2="SourceAlpha" operator="in"/>
    </filter>

    <clipPath id="{p}Tile">
      <rect x="0" y="0" width="512" height="512" rx="118" ry="118"/>
    </clipPath>
    <clipPath id="{p}CrownClip">
      <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="{CROWN_CLIP_R:g}"/>
    </clipPath>
  </defs>"""


def tile_open(p: str) -> str:
    """圆角方形玻璃底板的背景层（未闭合，需接 tile_close）。"""
    return f"""  <g clip-path="url(#{p}Tile)">
    <rect width="512" height="512" fill="url(#{p}Bg)"/>

    <!-- 玻璃背后的模糊林冠 -->
    <g filter="url(#{p}BlurXl)" opacity=".7">
      <circle cx="196" cy="196" r="120" fill="#6fe0ac" fill-opacity=".30"/>
      <circle cx="330" cy="320" r="108" fill="#1f9e6d" fill-opacity=".38"/>
      <circle cx="212" cy="360" r="98" fill="#08251c" fill-opacity=".44"/>
    </g>

    <rect width="512" height="512" fill="url(#{p}Spot)"/>"""


def tile_close(p: str) -> str:
    """玻璃斜向反光 + 暗角 + 磨砂颗粒 + 玻璃边缘，并闭合底板 group。"""
    return f"""
    <rect x="-200" y="118" width="960" height="92" fill="#ffffff" fill-opacity=".055"
          transform="rotate(-24 256 256)" filter="url(#{p}BlurMd)"/>
    <rect width="512" height="512" fill="url(#{p}Vig)"/>
    <rect width="512" height="512" filter="url(#{p}Frost)" opacity=".11"/>
    <rect x="1.5" y="1.5" width="509" height="509" rx="117" ry="117"
          fill="none" stroke="#ffffff" stroke-opacity=".22" stroke-width="3"/>
    <rect x="4" y="4" width="504" height="504" rx="115" ry="115"
          fill="none" stroke="#ffffff" stroke-opacity=".10" stroke-width="1"/>
  </g>"""


def glyph(p: str, shadow: bool = False, shadow_fill: str = "#04231a",
          shadow_opacity: str = ".22", glow: bool = False) -> str:
    """树 + 定位针，磨砂玻璃样式。"""
    lobes = "\n".join(
        f'            <circle cx="{x:g}" cy="{y:g}" r="{LOBE_R:g}"/>' for x, y in LOBES
    )
    parts = [f'  <g transform="{GLYPH_SHIFT}">']

    if glow:
        parts.append(
            f"""
    <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="150" fill="url(#{p}Halo)"
            filter="url(#{p}BlurMd)" opacity=".55"/>"""
        )

    if shadow:
        parts.append(
            f"""
    <!-- 投影，保证在浅色背景上也能分辨 -->
    <g transform="translate(0 12)" filter="url(#{p}BlurMd)"
       fill="{shadow_fill}" fill-opacity="{shadow_opacity}">
      <path fill-rule="evenodd" d="{PIN_FULL}"/>
      <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="{CROWN_R:g}"/>
      <path d="{TRUNK}"/>
    </g>"""
        )

    parts.append(
        f"""
    <!-- 树干（先画，顶部被树冠盖住） -->
    <path d="{TRUNK}" fill="url(#{p}Glass)"/>
    <path d="{TRUNK}" fill="none" stroke="url(#{p}Rim)" stroke-width="4"
          stroke-linejoin="round"/>

    <!-- 树冠 -->
    <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="{CROWN_R:g}" fill="url(#{p}Crown)"/>
    <g clip-path="url(#{p}CrownClip)" filter="url(#{p}BlurSm)" opacity=".9">
      <g fill="#ffffff" fill-opacity=".10" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.2">
{lobes}
      </g>
      <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="34" fill="#ffffff" fill-opacity=".10"/>
    </g>
    <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="{CROWN_R:g}" fill="none"
            stroke="url(#{p}Rim)" stroke-width="4"/>
    <circle cx="{CROWN_CX:g}" cy="{CROWN_CY:g}" r="{CROWN_CLIP_R - 2:g}" fill="none"
            stroke="#ffffff" stroke-opacity=".10" stroke-width="1"/>

    <!-- 定位针 -->
    <path fill-rule="evenodd" d="{PIN_FULL}" fill="url(#{p}Glass)"/>
    <path fill-rule="evenodd" d="{PIN_FULL}" fill="none" stroke="url(#{p}Rim)" stroke-width="4"
          stroke-linejoin="round"/>
    <circle cx="256" cy="116" r="30" fill="#ffffff" fill-opacity=".30" filter="url(#{p}Glow)"/>"""
    )

    parts.append("  </g>")
    return "\n".join(parts)


def svg_doc(prefix: str, body: str, width: int, height: int,
            title: str, desc: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"
     role="img" aria-labelledby="{prefix}Title {prefix}Desc">
  <title id="{prefix}Title">{title}</title>
  <desc id="{prefix}Desc">{desc}</desc>

{defs(prefix)}

{body}
</svg>
"""


# ============================================================
# 1. 应用图标
# ============================================================

def build_icon() -> str:
    p = "i"
    body = "\n".join([
        tile_open(p),
        glyph(p),
        tile_close(p),
    ])
    return svg_doc(p, body, 512, 512, "Tree Mapper",
                   "Tree Mapper 应用图标：磨砂玻璃材质的树与定位针")


# ============================================================
# 2. 透明标记
# ============================================================

def build_mark() -> str:
    p = "m"
    body = "\n".join([
        f'  <g transform="translate(256 256) scale(1.14) translate(-256 -256)">',
        glyph(p, shadow=True, shadow_opacity=".26", glow=True),
        "  </g>",
    ])
    return svg_doc(p, body, 512, 512, "Tree Mapper 标记",
                   "透明背景的磨砂玻璃标记，适用于深色或图片背景")


# ============================================================
# 3. 实底圆形徽章
# ============================================================

def build_mark_solid() -> str:
    p = "s"
    body = f"""  <circle cx="256" cy="268" r="152" fill="#04231a" fill-opacity=".28" filter="url(#{p}BlurMd)"/>
  <circle cx="256" cy="256" r="150" fill="url(#{p}Bg)"/>
  <circle cx="256" cy="256" r="150" fill="url(#{p}Spot)"/>
  <circle cx="256" cy="256" r="150" filter="url(#{p}Frost)" opacity=".10"/>
  <circle cx="256" cy="256" r="149" fill="none" stroke="url(#{p}Rim)" stroke-width="3"/>
  <g transform="translate(256 256) scale(0.60) translate(-256 -260)">
{glyph(p)}
  </g>"""
    return svg_doc(p, body, 512, 512, "Tree Mapper 标记（实底版）",
                   "实底玻璃徽章版标记，任意背景均可使用")


# ============================================================
# 4 / 5. 横向标志
# ============================================================

def wordmark(x: int, main: str, sub: str, sub_opacity: str) -> str:
    return f"""  <g font-family="{FONT}">
    <text x="{x}" y="99" font-size="58" font-weight="600" letter-spacing="-1.2"
          textLength="350" lengthAdjust="spacingAndGlyphs" fill="{main}">Tree Mapper</text>
    <text x="{x + 1}" y="130" font-size="16.5" font-weight="600" letter-spacing="3"
          fill="{sub}" fill-opacity="{sub_opacity}">TREE LOCATION &amp; PLOT MAPPING</text>
  </g>"""


def build_logo() -> str:
    p = "l"
    body = "\n".join([
        f'  <use href="#{p}Icon" transform="translate(12 12) scale(0.3047)"/>',
        "",
        wordmark(196, "#12362a", "#1f6b4d", ".75"),
    ])
    doc = svg_doc(p, body, 600, 180, "Tree Mapper",
                  "Tree Mapper 横向标志（浅色背景版）")
    # 把图标做成可复用 group
    icon = f"""    <g id="{p}Icon">
{tile_open(p)}
{glyph(p)}
{tile_close(p)}
    </g>"""
    return doc.replace("  </defs>", icon + "\n  </defs>")


def build_logo_dark() -> str:
    p = "d"
    body = "\n".join([
        '  <ellipse cx="94" cy="90" rx="88" ry="88" fill="url(#dAura)"/>',
        "",
        f'  <use href="#{p}Mark" transform="translate(7 3) scale(0.34)"/>',
        "",
        wordmark(180, "#f2fffa", "#9df5cb", ".72"),
    ])
    doc = svg_doc(p, body, 600, 180, "Tree Mapper",
                  "Tree Mapper 横向标志（深色背景版）")
    aura = """    <radialGradient id="dAura" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#3fc98f" stop-opacity=".45"/>
      <stop offset="55%" stop-color="#1f8b5f" stop-opacity=".18"/>
      <stop offset="1" stop-color="#1f8b5f" stop-opacity="0"/>
    </radialGradient>
    <g id="dMark">
"""
    doc = doc.replace("  </defs>", aura + glyph(p, shadow=True, shadow_opacity=".30") + "\n    </g>\n  </defs>")
    return doc


# ============================================================
# 主流程
# ============================================================

def main() -> None:
    outputs = {
        "treemapper-icon.svg": build_icon(),
        "treemapper-mark.svg": build_mark(),
        "treemapper-mark-solid.svg": build_mark_solid(),
        "treemapper-logo.svg": build_logo(),
        "treemapper-logo-dark.svg": build_logo_dark(),
    }
    for name, content in outputs.items():
        path = HERE / name
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {name:28s} {len(content.encode('utf-8')):7d} bytes")


if __name__ == "__main__":
    main()
