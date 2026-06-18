import pytest
import os

from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright, ViewportSize

from pages.main_books_page import MainBooksPage
from pages.book_page import BookPage
from pages.cart_page import CartPage


@pytest.fixture
def main_books_page(page):
    return MainBooksPage(page)

@pytest.fixture
def book_page(page):
    return BookPage(page)

@pytest.fixture
def cart_page(page):
    return CartPage(page)

SCREENSHOTS_DIR = Path("screenshots")
TRACES_DIR = Path("traces")
VIDEOS_DIR = Path("videos")
HEADLESS = os.getenv("HEADLESS", "1") not in ("0", "false", "False")

@pytest.fixture(scope="session", autouse=True)
def directories():
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    TRACES_DIR.mkdir(exist_ok=True)

@pytest.fixture(scope="session")
def timestamp():
    return datetime.now().strftime("%d_%m_%Y_%H_%M_%S")

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=HEADLESS)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser, request, timestamp):
    request.node.now = timestamp
    context = browser.new_context(
        locale="ru-RU",
        ignore_https_errors=True,
        viewport=ViewportSize(width=1440, height=875)
    )
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    try:
        yield context
    finally:
        failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
        try:
            if failed:
                trace_name = f"{request.node.name}_{timestamp}.zip"
                context.tracing.stop(path=str(TRACES_DIR / trace_name))
            else:
                context.tracing.stop()
        finally:
            context.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    try:
        yield page
    finally:
        page.close()
