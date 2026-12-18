import time

from playwright.sync_api import sync_playwright

def geturlInputs():
    url = input("Enter url here :::>> ")
    if url != 'q':
        readandclickFileButton(url)



def readandclickFileButton(url):

    with sync_playwright() as r:
        browser = r.chromium.launch(headless=False)
        page = browser.new_page()

        def handle_dialog(dialog):
            print("dialog type : ", dialog.type)
            print("dialog text : ", dialog.text)
            print("hello")

        page.goto(url)

        page.evaluate(
            """
            document.getElementById('file').disabled = false;
            document.getElementById('file').click();
            """
        )

        page.wait_for_timeout(5000)

        print("current url : " , page.url)


        page.mouse.click(661, 160)

        print("Url : " + url + " : is clicked")
        page.wait_for_timeout(3000)

    geturlInputs()


geturlInputs()

