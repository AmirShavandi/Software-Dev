import webview
import os
import sys

path = 'file://' + os.path.abspath('index.html')

class API:
    def quit(self):
        sys.exit()

def launch():
    api = API()
    # fullscreen=True makes it cover the whole projector
    window = webview.create_window(
        'BC_CAREER_PROJ',
        path,
        js_api=api,
        fullscreen=True
    )
    webview.start()

if __name__ == '__main__':
    launch()