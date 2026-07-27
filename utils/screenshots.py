#implementing separate module for screenshots
#from conftest moved the folder creation & screenshot taking functionality
from pathlib import Path

def take_screenshot(page,test_name):
    PARENT_DIR = Path(__file__).parent.parent
    SCREENSHOT_DIR = PARENT_DIR/"screenshots"
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    screenshot_path = SCREENSHOT_DIR /f"{test_name}_failure.png"
    page.screenshot(path=str(screenshot_path))
    return screenshot_path
