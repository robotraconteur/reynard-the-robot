import sys
import webbrowser
import importlib_resources

# The GUI shows the Reynard web page in a window using the operating system's web view (pywebview): Edge WebView2 on
# Windows, WKWebView on macOS, and WebKitGTK or Qt on Linux. No browser engine is bundled.

_gui_available = True

try:
    import webview
except ImportError:
    _gui_available = False


class ReynardGui:
    def __init__(self, url="http://localhost:29201"):
        self.url = url

    @staticmethod
    def gui_available():
        return _gui_available

    def run_gui(self):
        """Show the Reynard window and return when it is closed.

        Returns False without showing a window if no web view is available (for example on Linux without the GTK or
        Qt packages that pywebview needs); the caller can open a web browser instead."""
        # Windows (WinForms) needs an .ico file; GTK and Qt take a PNG
        icon_name = 'rricon.ico' if sys.platform == 'win32' else 'rricon.png'
        icon_path = str(importlib_resources.files(__package__) / 'web_static' / icon_name)
        try:
            webview.create_window("Reynard the Robot", self.url, width=1040, height=890)
            webview.start(icon=icon_path)
        except Exception as e:
            print(f"Could not open the Reynard window ({e})")
            return False
        return True

    def open_browser(self):
        webbrowser.open(self.url)
