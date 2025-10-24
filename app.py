
from pathlib import Path
import tempfile
import folium
import sys
import os
import io


from PySide6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QWidget,
    QLabel, QSizePolicy, QPushButton
)
from PySide6.QtCore import QUrl,QTimer
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineProfile, QWebEngineSettings


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Surf Spots Map")
        self.setMinimumSize(800, 600)


        coordinate = (34.0195, -118.4912)  # Example coordinates (Santa Monica, CA)
        map = folium.Map(location=(45.5236, -122.6750))

        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".html", dir="./html_data")
        #tmp.close()
        
        map.save(tmp.name)
        self._tmp_path = os.path.abspath(tmp.name)
        print("Temp map saved to:", self._tmp_path)

        profile = QWebEngineProfile.defaultProfile()
        profile.setHttpCacheType(QWebEngineProfile.NoCache)
        profile.setPersistentCookiesPolicy(QWebEngineProfile.AllowPersistentCookies)

        self.webView = QWebEngineView()
        self.webView.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.webView.setMinimumSize(400, 300)

        settings = self.webView.settings()
        settings.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessFileUrls, True)


        self.webView.loadFinished.connect(lambda ok: print("loadFinished:", ok, "url:", self.webView.url().toString()))
        self.webView.loadProgress.connect(lambda progress: print("loadProgress:", progress))

        self.webView.setUrl(QUrl.fromLocalFile(self._tmp_path))
        self.webView.load(self.webView.url())
        self.setCentralWidget(self.webView)



        

    def closeEvent(self, event):
        try:
            os.remove(self._tmp_path)
        except Exception:
            pass
        super().closeEvent(event)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()