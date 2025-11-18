#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <limits>

class ReadmePrinter {
private:
    std::vector<std::string> readmeContent;

public:
    ReadmePrinter() {
        // 初始化 README 内容
        initializeContent();
    }

    void initializeContent() {
        readmeContent = {
            "# SimpleFirefox - 简易版 Firefox 浏览器",
            "",
            "一个基于 Python3 和 PyQt6 开发的简易版 Firefox 浏览器，具备基本的网页浏览功能和现代化的用户界面。",
            "",
            "## 🌟 特性",
            "",
            "### 核心功能",
            "- 🌐 **完整的网页浏览** - 基于 Qt WebEngine，支持现代网页技术",
            "- 🏠 **自定义主页** - 默认设置为 DeepSeek 首页",
            "- 🔍 **智能搜索** - 使用 Bing 作为默认搜索引擎",
            "- 📑 **多标签页浏览** - 支持新建、关闭、拖拽排序标签页",
            "",
            "### 书签管理",
            "- 📌 **书签工具栏** - 顶部快速访问常用书签",
            "- ➕ **一键添加书签** - 快速添加当前页面到书签",
            "- 🗂️ **书签管理** - 完整的书签添加、删除、打开功能",
            "- 💾 **持久化存储** - 书签自动保存到本地文件",
            "",
            "### 历史记录",
            "- 📚 **浏览历史** - 自动记录访问的网页",
            "- ⏰ **时间戳记录** - 显示每个页面的访问时间",
            "- 🗑️ **历史管理** - 查看和清除浏览历史",
            "- 🔄 **快速访问** - 双击历史记录项直接打开",
            "",
            "### 用户界面",
            "- 🎨 **现代化设计** - 基于 PyQt6 的 Fusion 样式",
            "- ⌨️ **键盘快捷键** - 支持常用操作的快捷键",
            "- 📱 **高DPI支持** - 适配高分辨率显示器",
            "- 🌍 **多平台支持** - Windows、Linux、macOS",
            "",
            "## 🚀 快速开始",
            "",
            "### 系统要求",
            "- Python 3.8 或更高版本",
            "- 支持的操作系统：Windows 10+/Ubuntu 18.04+/macOS 10.14+",
            "",
            "### 安装依赖",
            "",
            "#### Ubuntu/Debian",
            "```bash",
            "# 安装系统依赖",
            "sudo apt update",
            "sudo apt install python3 python3-pip python3-venv",
            "",
            "# 安装 Qt 运行时库",
            "sudo apt install libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-xinerama0 libxcb-xfixes0 libgl1-mesa-dev libegl1 libopengl0",
            "```",
            "",
            "#### Windows",
            "```bash",
            "# 需要安装 Microsoft Visual C++ Redistributable",
            "# 下载地址：https://aka.ms/vs/16/release/vc_redist.x64.exe",
            "```",
            "",
            "#### macOS",
            "```bash",
            "# 使用 Homebrew 安装依赖",
            "brew install python3",
            "```",
            "",
            "### 安装 Python 包",
            "```bash",
            "pip3 install PyQt6 PyQt6-WebEngine",
            "```",
            "",
            "### 运行浏览器",
            "```bash",
            "python3 simple.py",
            "```",
            "",
            "## 📦 打包为独立应用",
            "",
            "### 安装打包工具",
            "```bash",
            "pip3 install pyinstaller",
            "```",
            "",
            "### 使用构建脚本",
            "```bash",
            "# 运行构建脚本",
            "python3 build_fixed.py",
            "",
            "# 或者直接使用 PyInstaller",
            "python3 -m PyInstaller --name=SimpleFirefox --windowed --onefile --hidden-import=PyQt6.QtWebEngineWidgets --hidden-import=PyQt6.QtWebEngineCore simple.py",
            "```",
            "",
            "### 打包后的文件",
            "- **Windows**: `dist/SimpleFirefox.exe`",
            "- **Linux**: `dist/SimpleFirefox`",
            "- **macOS**: `dist/SimpleFirefox.app`",
            "",
            "打包后的应用不依赖 Python 环境，可以直接分发运行。",
            "",
            "## 🎯 使用方法",
            "",
            "### 基本操作",
            "1. **输入网址**: 在地址栏输入 URL 按回车",
            "2. **搜索内容**: 在地址栏输入关键词按回车进行搜索",
            "3. **新建标签**: 点击新建标签页按钮或使用 `Ctrl+T`",
            "4. **导航**: 使用前进、后退、刷新、主页按钮",
            "",
            "### 快捷键",
            "| 功能 | 快捷键 |",
            "|------|--------|",
            "| 新建标签页 | `Ctrl + T` |",
            "| 刷新页面 | `F5` |",
            "| 前进 | `Alt + →` |",
            "| 后退 | `Alt + ←` |",
            "| 主页 | `Alt + Home` |",
            "| 聚焦地址栏 | `Ctrl + L` |",
            "",
            "### 书签管理",
            "1. **添加书签**: 点击\"添加书签\"按钮将当前页面加入书签",
            "2. **管理书签**: 点击\"书签管理\"查看和整理所有书签",
            "3. **快速访问**: 使用顶部书签工具栏快速打开常用网站",
            "",
            "### 历史记录",
            "1. **查看历史**: 点击\"历史记录\"按钮查看浏览历史",
            "2. **清除历史**: 在历史记录对话框中可以清除所有历史",
            "3. **快速打开**: 双击历史记录项可直接打开对应网页",
            "",
            "## 🗂️ 项目结构",
            "",
            "```",
            "SimpleFirefox/",
            "├── simple.py              # 主程序文件",
            "├── build_fixed.py         # 构建脚本",
            "├── browser_data/          # 数据存储目录（自动创建）",
            "│   ├── bookmarks.json     # 书签文件",
            "│   └── history.json       # 历史记录文件",
            "├── dist/                  # 打包输出目录",
            "│   └── SimpleFirefox      # 可执行文件",
            "└── README.md              # 项目说明文档",
            "```",
            "",
            "## 🔧 自定义配置",
            "",
            "### 修改默认主页",
            "在 `simple.py` 中修改 `home_page` 变量：",
            "```python",
            "self.home_page = \"https://your-preferred-homepage.com\"",
            "```",
            "",
            "### 更换搜索引擎",
            "在 `simple.py` 中修改 `search_engine` 变量：",
            "```python",
            "self.search_engine = \"https://www.google.com/search?q=\"",
            "```",
            "",
            "### 调整界面样式",
            "修改 `app.setStyle('Fusion')` 来更换界面主题。",
            "",
            "## 🐛 故障排除",
            "",
            "### 常见问题",
            "",
            "**问题1**: 运行时提示缺少 Qt 库",
            "**解决**: 安装对应的 Qt 运行时库（见安装依赖部分）",
            "",
            "**问题2**: 网页显示异常或空白",
            "**解决**: 检查网络连接，确保 Qt WebEngine 正常工作",
            "",
            "**问题3**: 打包后无法运行",
            "**解决**: 确保所有隐藏导入都已包含，使用 `--hidden-import` 参数",
            "",
            "**问题4**: 书签/历史记录丢失",
            "**解决**: 检查 `browser_data` 目录的读写权限",
            "",
            "### 日志调试",
            "运行时可添加环境变量查看详细日志：",
            "```bash",
            "QT_LOGGING_RULES=\"qt.webenginecontext.debug=true\" ./dist/SimpleFirefox",
            "```",
            "",
            "## 🤝 贡献",
            "",
            "欢迎提交 Issue 和 Pull Request 来改进这个项目！",
            "",
            "### 开发计划",
            "- [ ] 添加下载管理器",
            "- [ ] 实现隐私浏览模式",
            "- [ ] 添加插件支持",
            "- [ ] 改进用户设置界面",
            "",
            "## 📄 许可证",
            "",
            "本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。",
            "",
            "## 🙏 致谢",
            "",
            "- 感谢 [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) 提供强大的 GUI 框架",
            "- 感谢 [Qt](https://www.qt.io/) 提供的跨平台应用开发框架",
            "- 感谢所有开源社区的贡献者"
        };
    }

    void printToConsole() {
        std::cout << "=== SimpleFirefox README ===" << std::endl;
        std::cout << std::endl;
        
        for (const auto& line : readmeContent) {
            std::cout << line << std::endl;
        }
        
        std::cout << std::endl;
        std::cout << "=== END ===" << std::endl;
    }

    bool saveToFile(const std::string& filename = "README.md") {
        std::ofstream file(filename);
        if (!file.is_open()) {
            std::cerr << "错误: 无法创建文件 " << filename << std::endl;
            return false;
        }

        for (const auto& line : readmeContent) {
            file << line << std::endl;
        }

        file.close();
        std::cout << "README 文件已保存到: " << filename << std::endl;
        return true;
    }

    void displayMenu() {
        std::cout << "\n=== SimpleFirefox README 生成器 ===" << std::endl;
        std::cout << "1. 在控制台显示 README" << std::endl;
        std::cout << "2. 保存 README 到文件" << std::endl;
        std::cout << "3. 同时显示和保存" << std::endl;
        std::cout << "4. 退出" << std::endl;
        std::cout << "请选择操作 (1-4): ";
    }

    void run() {
        int choice = 0;
        
        while (true) {
            displayMenu();
            std::cin >> choice;
            
            switch (choice) {
                case 1:
                    printToConsole();
                    break;
                case 2:
                    saveToFile();
                    break;
                case 3:
                    printToConsole();
                    saveToFile();
                    break;
                case 4:
                    std::cout << "再见！" << std::endl;
                    return;
                default:
                    std::cout << "无效选择，请重新输入！" << std::endl;
                    break;
            }
            
            // 清空输入缓冲区
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    }
};

int main() {
    std::cout << "SimpleFirefox README 生成器 v1.0" << std::endl;
    std::cout << "================================" << std::endl;
    
    ReadmePrinter printer;
    printer.run();
    
    return 0;
}