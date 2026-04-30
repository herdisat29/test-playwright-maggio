class LoginPage:
    def __init__(self, page):
        self.page = page
        self.url = "https://pj.maggio.seru.app/web/login"

    def goto(self):
        self.page.goto(self.url)

    def login(self, username, password):
        self.page.get_by_role("textbox", name="Email").fill(username)
        self.page.get_by_role("textbox", name="Email").press("Tab")
        self.page.get_by_role("textbox", name="Password").fill(password)
        self.page.get_by_role("button", name="Log in").click()
        self.page.wait_for_load_state("load")

    def go_to_home(self):
        self.page.goto("https://pj.maggio.seru.app/web#action=114&active_id=mail.box_inbox&cids=1&menu_id=91")
        self.page.get_by_role("link").click()
        self.page.wait_for_load_state("load")