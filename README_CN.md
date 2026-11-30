# Tree Mapper

移动端离线单木数据野外查看、验证与编辑工具。

## 平台

- **网页版**：打开 `index.html` 直接在浏览器中使用
- **安卓版**：通过 Capacitor 打包为 APK，完全离线运行

## 打包 APK

```bash
npm install     # 首次执行
npm run sync    # 将 www/ 同步到 android 工程（cap sync android）
npm run apk     # 输出 android/app/build/outputs/apk/debug/app-debug.apk
```

- 也可直接用 Android Studio 打开 `android/` 目录构建。
- Capacitor 8 需要 JDK 21；本机 `JAVA_HOME` 若是 JDK 17，已在
  `android/gradle.properties` 中用 `org.gradle.java.home` 指向 JDK 21。
- 当前应用入口为单文件版本：
  `treemapper-menu-record-v18.html` → `index.html` → `www/index.html`
  （依赖已内联，无需外部 js/css）。改动功能后请同步这三个文件，再执行 `npm run sync`。
- 权限：相机（扫码）、定位（GPS 轨迹记录）、文件读写（CSV 导入/导出）。

## 数据格式

支持导入 CSV 文件（UTF-8 或 GBK 编码），包含以下字段：

| 字段 | 必需 | 说明 |
|------|------|------|
| `lidar_id` / `id` | ✅ | 树木唯一标识 |
| `x` | ✅ | X 坐标 (m) |
| `y` | ✅ | Y 坐标 (m) |
| `dbh` | | 胸径 (cm) |
| `height` | | 树高 (m) |
| `branch_height` | | 枝下高 (m) |
| `window` | | 生长窗口 |
| `real_id` | | 实地调查编号 |
| `notes` | | 备注 |

系统支持字段映射弹框，兼容不同列名。

## 工作流程

```
CSV 数据导入
    ↓
字段映射 → 二维画布显示单木分布
    ↓
双指缩放 / 单指平移浏览
    ↓
旋转滑块调整视角
    ↓
单击树木：首次红色高亮，再次打开编辑面板
长按空地：新增树木（十字线定位）
    ↓
修改属性（坐标、DBH、树高等）
    ↓
通过数据表查看/排序/定位
    ↓
导出修改后的 CSV
```

## 主要功能

### 数据管理
- **CSV 导入**：自动检测字段映射，支持 UTF-8 / GBK 编码，支持单位换算
- **CSV 导出**：导出旋转后的坐标 + 全部属性，BOM 头兼容 Excel
- **自动保存**：编辑后自动写入 IndexedDB，关闭再打开数据不丢失
- **操作日志**：记录每次新增/编辑/删除，支持撤销重做，支持回退到指定操作
- **一键清空**：清除所有树木和边界点，有数据时二次确认

### 画布交互
- **单指拖拽**：平移视口
- **双指缩放**：以初始锚点为中心缩放，锁定不漂移
- **旋转**：底部滑块调整旋转角度（0-360°），支持锁定
- **显示开关**：Tree ID / DBH / Real ID 标签独立控制
- **DBH 比例**：滑块调整树木圆点大小

### 树木颜色
| 来源 | 填充色 | 边框色 |
|------|--------|--------|
| 导入 (imported) | 🟢 绿色 | 深绿 |
| 新增 (added) | 🟡 黄色 | 深黄 |
| 选中/高亮 | 🔴 红色 | 深红 |

### 数据表
- 点击 📊 打开，显示旋转后坐标
- 支持 ⬆⬇ 排序：点击表头升序 → 降序 → 恢复默认
- ⊕ 按钮定位树木到画布中心
- 单击行打开编辑面板

### 样地边界
- 点击 📍 导入边界点文件（支持 `Index,X,Y,Z,...` 格式）
- 以小黑圆点显示在画布上
- 随旋转同步转动
- 边界点自动持久化，APP 重启后依然显示
- 不参与保存/导出操作

### 其他
- **撤销/重做**：↩ / ↪ 按钮
- **键盘快捷键**：Ctrl+Z 撤销，Ctrl+Shift+Z 重做
- **操作日志**：底部面板可展开/折叠

## 技术架构

```
treemapper-menu-record-v18.html  → 单文件源码（功能改动请改这里）
index.html                       → 浏览器版入口（与上面同一文件）
www/index.html                   → Capacitor webDir 入口（同一文件）
www/sample_data.csv              → 15 棵单木示例数据
www/sample_boundary.txt          → 样地边界示例
```

应用为单文件构建：样式、PapaParse、ZXing 扫码库全部内联在 HTML 中，没有外部 js/css 依赖。

Android 端通过 `MainActivity.java` 暴露原生接口 `ImportHelper` / `ExportHelper`，实现文件选择器访问和 Download 保存；
启动页已移除，App 直接进入 WebView。

## 测试数据

- `sample_data.csv` — 15 棵单木示例数据
