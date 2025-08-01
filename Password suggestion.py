import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
import os

class HTMLViewer(QMainWindow):
    def __init__(self, html_file_path):
        super().__init__()
        self.setWindowTitle("برنامج توليد كلمات الممرور واليميلات ")

        # إعداد المتصفح
        self.browser = QWebEngineView()

        # تحميل ملف HTML
        if os.path.exists(html_file_path):
            file_url = QUrl.fromLocalFile(os.path.abspath(html_file_path))
            self.browser.load(file_url)
        else:
            self.browser.setHtml("<h1>الملف غير موجود</h1>")

        # واجهة المستخدم
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(self.browser)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # ضع هنا مسار ملف HTML المراد عرضه
    html_file = "stting/zipper/index.html"  # غيره حسب اسم ومكان الملف

    viewer = HTMLViewer(html_file)
    viewer.resize(1000, 600)
    viewer.show()

    sys.exit(app.exec_())
