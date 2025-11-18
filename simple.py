import sys
import os
import json
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from PyQt6.QtWebEngineWidgets import *
from PyQt6.QtWebEngineCore import QWebEngineSettings, QWebEngineProfile

class BrowserTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.browser = QWebEngineView()
        
        # 设置浏览器属性
        settings = self.browser.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.PluginsEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.FullScreenSupportEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.ScrollAnimatorEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.ErrorPageEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.AllowWindowActivationFromJavaScript, True)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.browser)
        self.setLayout(layout)
        
        # 连接信号
        self.browser.urlChanged.connect(self.on_url_changed)
        self.browser.titleChanged.connect(self.on_title_changed)
        self.browser.loadProgress.connect(self.on_load_progress)
        self.browser.loadStarted.connect(self.on_load_started)
        self.browser.loadFinished.connect(self.on_load_finished)
    
    def on_url_changed(self, url):
        if hasattr(self.parent(), 'parent_window'):
            self.parent().parent_window.update_url_bar(url)
    
    def on_title_changed(self, title):
        if hasattr(self.parent(), 'parent_window'):
            self.parent().parent_window.update_title(title)
    
    def on_load_progress(self, progress):
        if hasattr(self.parent(), 'parent_window'):
            self.parent().parent_window.update_progress(progress)
    
    def on_load_started(self):
        if hasattr(self.parent(), 'parent_window'):
            self.parent().parent_window.on_load_started()
    
    def on_load_finished(self, success):
        if hasattr(self.parent(), 'parent_window'):
            self.parent().parent_window.on_load_finished(success)
            # 添加到历史记录
            if success:
                browser = self.parent().parent_window.tabs.current_browser()
                if browser:
                    url = browser.url()
                    title = browser.page().title()
                    self.parent().parent_window.add_to_history(url, title)

class TabWidget(QTabWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.close_tab)
        self.setMovable(True)
        
    def add_new_tab(self, url=None, label="新标签页"):
        if url is None:
            url = QUrl("https://www.bing.com")
        
        browser_tab = BrowserTab(self)
        index = self.addTab(browser_tab, QIcon(), label)
        self.setCurrentIndex(index)
        
        browser_tab.browser.setUrl(url)
        return browser_tab
    
    def close_tab(self, index):
        if self.count() > 1:
            self.removeTab(index)
        else:
            self.parent_window.close()

    def current_browser(self):
        current_widget = self.currentWidget()
        if current_widget:
            return current_widget.browser
        return None

class SimpleFirefox(QMainWindow):
    def __init__(self):
        super().__init__()
        self.home_page = "https://www.bing.com"
        self.search_engine = "https://www.bing.com/search?q="
        self.history = []
        self.max_history = 100
        self.bookmarks = []
        self.bookmarks_file = "bookmarks.json"
        
        # 设置用户代理，模拟 Firefox
        profile = QWebEngineProfile.defaultProfile()
        profile.setHttpUserAgent(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0"
        )
        
        self.init_ui()
        self.load_bookmarks()
        
    def init_ui(self):
        self.setWindowTitle("简易版浏览器")
        self.setGeometry(100, 100, 1400, 900)
        
        # 设置应用图标（使用系统图标）
        self.setWindowIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon))
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        central_widget.setLayout(layout)
        
        # 创建书签工具栏
        self.create_bookmarks_toolbar()
        
        # 创建导航工具栏
        self.create_toolbar()
        
        # 创建标签页部件
        self.tabs = TabWidget(self)
        layout.addWidget(self.tabs)
        
        # 创建状态栏
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
        
        # 添加第一个标签页
        self.tabs.add_new_tab(QUrl(self.home_page), "DeepSeek")
        
    def create_bookmarks_toolbar(self):
        """创建书签工具栏"""
        self.bookmarks_toolbar = QToolBar("书签工具栏")
        self.bookmarks_toolbar.setMovable(False)
        self.addToolBar(self.bookmarks_toolbar)
        
        # 刷新书签工具栏
        self.refresh_bookmarks_toolbar()
        
    def create_toolbar(self):
        toolbar = QToolBar("导航工具栏")
        toolbar.setMovable(False)
        toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(toolbar)
        
        # 新建标签页按钮
        new_tab_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogNewFolder),
            "新建标签页", 
            self
        )
        new_tab_btn.triggered.connect(self.add_new_tab)
        new_tab_btn.setShortcut("Ctrl+T")
        toolbar.addAction(new_tab_btn)
        
        toolbar.addSeparator()
        
        # 后退按钮
        back_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_ArrowBack),
            "后退", 
            self
        )
        back_btn.triggered.connect(self.go_back)
        back_btn.setShortcut("Alt+Left")
        toolbar.addAction(back_btn)
        
        # 前进按钮
        forward_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_ArrowForward),
            "前进", 
            self
        )
        forward_btn.triggered.connect(self.go_forward)
        forward_btn.setShortcut("Alt+Right")
        toolbar.addAction(forward_btn)
        
        # 刷新按钮
        refresh_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_BrowserReload),
            "刷新", 
            self
        )
        refresh_btn.triggered.connect(self.refresh)
        refresh_btn.setShortcut("F5")
        toolbar.addAction(refresh_btn)
        
        # 主页按钮
        home_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_DirHomeIcon),
            "主页", 
            self
        )
        home_btn.triggered.connect(self.load_home_page)
        home_btn.setShortcut("Alt+Home")
        toolbar.addAction(home_btn)
        
        toolbar.addSeparator()
        
        # 地址栏
        address_label = QLabel("地址:")
        toolbar.addWidget(address_label)
        
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("输入网址或搜索内容...")
        self.url_bar.setMinimumWidth(400)
        self.url_bar.returnPressed.connect(self.load_url)
        toolbar.addWidget(self.url_bar)
        
        # 搜索按钮
        search_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogContentsView),
            "搜索", 
            self
        )
        search_btn.triggered.connect(self.search)
        search_btn.setShortcut("Ctrl+L")
        toolbar.addAction(search_btn)
        
        toolbar.addSeparator()
        
        # 书签按钮
        bookmark_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_DialogSaveButton),
            "添加书签", 
            self
        )
        bookmark_btn.triggered.connect(self.add_current_to_bookmarks)
        toolbar.addAction(bookmark_btn)
        
        # 书签管理按钮
        bookmarks_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_DirLinkIcon),
            "书签管理", 
            self
        )
        bookmarks_btn.triggered.connect(self.show_bookmarks)
        toolbar.addAction(bookmarks_btn)
        
        # 历史记录按钮
        history_btn = QAction(
            self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView),
            "历史记录", 
            self
        )
        history_btn.triggered.connect(self.show_history)
        toolbar.addAction(history_btn)
        
    def refresh_bookmarks_toolbar(self):
        """刷新书签工具栏"""
        # 清除现有书签按钮
        for action in self.bookmarks_toolbar.actions():
            self.bookmarks_toolbar.removeAction(action)
        
        # 添加书签按钮
        for bookmark in self.bookmarks[:10]:  # 只显示前10个书签
            action = QAction(bookmark['title'], self)
            action.triggered.connect(lambda checked, url=bookmark['url']: self.navigate_to_url(url))
            self.bookmarks_toolbar.addAction(action)
    
    def load_bookmarks(self):
        """加载书签"""
        try:
            if os.path.exists(self.bookmarks_file):
                with open(self.bookmarks_file, 'r', encoding='utf-8') as f:
                    self.bookmarks = json.load(f)
            else:
                # 默认书签
                self.bookmarks = [
                    {'title': 'DeepSeek', 'url': 'https://www.deepseek.com'},
                    {'title': 'Bing', 'url': 'https://www.bing.com'},
                    {'title': 'GitHub', 'url': 'https://github.com'}
                ]
                self.save_bookmarks()
        except Exception as e:
            print(f"加载书签失败: {e}")
            self.bookmarks = []
    
    def save_bookmarks(self):
        """保存书签"""
        try:
            with open(self.bookmarks_file, 'w', encoding='utf-8') as f:
                json.dump(self.bookmarks, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存书签失败: {e}")
    
    def add_current_to_bookmarks(self):
        """添加当前页面到书签"""
        browser = self.tabs.current_browser()
        if browser:
            url = browser.url().toString()
            title = browser.page().title() or url
            
            # 检查是否已经存在
            for bookmark in self.bookmarks:
                if bookmark['url'] == url:
                    QMessageBox.information(self, "提示", "该页面已在书签中！")
                    return
            
            # 添加新书签
            self.bookmarks.append({
                'title': title,
                'url': url
            })
            self.save_bookmarks()
            self.refresh_bookmarks_toolbar()
            QMessageBox.information(self, "成功", "已添加到书签！")
    
    def show_bookmarks(self):
        """显示书签管理对话框"""
        dialog = QDialog(self)
        dialog.setWindowTitle("书签管理")
        dialog.setGeometry(200, 200, 600, 400)
        
        layout = QVBoxLayout()
        
        # 书签列表
        bookmarks_list = QListWidget()
        for bookmark in self.bookmarks:
            list_item = QListWidgetItem(f"{bookmark['title']}\n{bookmark['url']}")
            list_item.setData(Qt.ItemDataRole.UserRole, bookmark['url'])
            bookmarks_list.addItem(list_item)
        
        layout.addWidget(bookmarks_list)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        add_btn = QPushButton("添加当前页面")
        add_btn.clicked.connect(lambda: self.add_current_to_bookmarks_dialog(dialog))
        
        remove_btn = QPushButton("删除选中书签")
        remove_btn.clicked.connect(lambda: self.remove_bookmark(bookmarks_list))
        
        open_btn = QPushButton("打开选中书签")
        open_btn.clicked.connect(lambda: self.open_bookmark(bookmarks_list))
        
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.close)
        
        button_layout.addWidget(add_btn)
        button_layout.addWidget(remove_btn)
        button_layout.addWidget(open_btn)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        dialog.setLayout(layout)
        
        dialog.exec()
    
    def add_current_to_bookmarks_dialog(self, dialog):
        """在书签对话框中添加当前页面"""
        self.add_current_to_bookmarks()
        dialog.close()
        self.show_bookmarks()
    
    def remove_bookmark(self, bookmarks_list):
        """删除选中的书签"""
        current_row = bookmarks_list.currentRow()
        if current_row >= 0:
            del self.bookmarks[current_row]
            self.save_bookmarks()
            bookmarks_list.takeItem(current_row)
            self.refresh_bookmarks_toolbar()
    
    def open_bookmark(self, bookmarks_list):
        """打开选中的书签"""
        current_item = bookmarks_list.currentItem()
        if current_item:
            url = current_item.data(Qt.ItemDataRole.UserRole)
            self.navigate_to_url(url)
    
    def add_to_history(self, url, title):
        """添加页面到历史记录"""
        history_item = {
            'url': url.toString(),
            'title': title or url.toString(),
            'timestamp': QDateTime.currentDateTime().toString("yyyy-MM-dd hh:mm:ss")
        }
        
        # 避免重复添加相同的URL
        if self.history and self.history[-1]['url'] == history_item['url']:
            return
            
        self.history.append(history_item)
        
        # 限制历史记录数量
        if len(self.history) > self.max_history:
            self.history.pop(0)
    
    def show_history(self):
        """显示历史记录对话框"""
        dialog = QDialog(self)
        dialog.setWindowTitle("浏览历史")
        dialog.setGeometry(200, 200, 600, 400)
        
        layout = QVBoxLayout()
        
        # 历史记录列表
        history_list = QListWidget()
        for item in reversed(self.history):
            list_item = QListWidgetItem(f"{item['title']}\n{item['url']}\n{item['timestamp']}")
            list_item.setData(Qt.ItemDataRole.UserRole, item['url'])
            history_list.addItem(list_item)
        
        layout.addWidget(history_list)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        clear_btn = QPushButton("清除历史记录")
        clear_btn.clicked.connect(lambda: self.clear_history(history_list))
        
        open_btn = QPushButton("打开选中页面")
        open_btn.clicked.connect(lambda: self.open_history_url(history_list))
        
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.close)
        
        button_layout.addWidget(clear_btn)
        button_layout.addWidget(open_btn)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        dialog.setLayout(layout)
        
        dialog.exec()
    
    def clear_history(self, history_list):
        """清除历史记录"""
        reply = QMessageBox.question(
            self, 
            "确认清除",
            "确定要清除所有历史记录吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.history.clear()
            history_list.clear()
    
    def open_history_url(self, history_list):
        """打开选中的历史记录URL"""
        current_item = history_list.currentItem()
        if current_item:
            url = current_item.data(Qt.ItemDataRole.UserRole)
            self.navigate_to_url(url)
    
    def add_new_tab(self):
        self.tabs.add_new_tab()
        
    def go_back(self):
        browser = self.tabs.current_browser()
        if browser and browser.history().canGoBack():
            browser.back()
            
    def go_forward(self):
        browser = self.tabs.current_browser()
        if browser and browser.history().canGoForward():
            browser.forward()
            
    def refresh(self):
        browser = self.tabs.current_browser()
        if browser:
            browser.reload()
            
    def load_home_page(self):
        browser = self.tabs.current_browser()
        if browser:
            browser.setUrl(QUrl(self.home_page))
            
    def load_url(self):
        url_text = self.url_bar.text().strip()
        
        if not url_text:
            return
            
        # 检查是否是有效的URL
        if '.' in url_text and not ' ' in url_text:
            # 可能是一个域名
            if not url_text.startswith(('http://', 'https://')):
                url_text = 'https://' + url_text
            self.navigate_to_url(url_text)
        else:
            # 进行搜索
            search_url = self.search_engine + url_text.replace(' ', '+')
            self.navigate_to_url(search_url)
            
    def search(self):
        self.load_url()
        
    def navigate_to_url(self, url):
        browser = self.tabs.current_browser()
        if browser:
            qurl = QUrl(url)
            if not qurl.isValid():
                # 如果URL无效，尝试搜索
                search_url = self.search_engine + url.replace(' ', '+')
                qurl = QUrl(search_url)
            
            browser.setUrl(qurl)
            
    def update_url_bar(self, url):
        self.url_bar.setText(url.toString())
        self.url_bar.setCursorPosition(0)
        
    def update_title(self, title):
        current_index = self.tabs.currentIndex()
        if title:
            # 限制标题长度
            short_title = (title[:25] + '...') if len(title) > 25 else title
            self.tabs.setTabText(current_index, short_title)
            self.setWindowTitle(f"{short_title} - 简易版浏览器")
        
    def update_progress(self, progress):
        self.progress_bar.setValue(progress)
        
    def on_load_started(self):
        self.progress_bar.setVisible(True)
        self.status_bar.showMessage("正在加载页面...")
        
    def on_load_finished(self, success):
        self.progress_bar.setVisible(False)
        if success:
            self.status_bar.showMessage("页面加载完成", 3000)
        else:
            self.status_bar.showMessage("页面加载失败", 5000)
            
    def closeEvent(self, event):
        """关闭事件处理"""
        reply = QMessageBox.question(
            self, 
            "确认退出",
            "确定要退出浏览器吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

def main():
    # 设置环境变量来启用高DPI缩放
    os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "1"
    os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
    
    app = QApplication(sys.argv)
    app.setApplicationName("简易版 浏览器")
    app.setApplicationVersion("1.0")
    
    # 设置样式
    app.setStyle('Fusion')
    
    # 设置字体
    font = QFont()
    if sys.platform == "win32":
        font.setFamily("Microsoft YaHei")
    elif sys.platform == "darwin":
        font.setFamily("PingFang SC")
    else:
        font.setFamily("Noto Sans")
    font.setPointSize(10)
    app.setFont(font)
    
    browser = SimpleFirefox()
    browser.show()
    
    sys.exit(app.exec())

if __name__ == '__main__':
    main()