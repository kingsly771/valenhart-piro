#!/usr/bin/env python3
"""
VALENHART PIRO v1.0
TikTok Account Generator
"as if it was normal humans that created it"
"""

import os
import re
import json
import time
import random
import secrets
import pickle
import logging
import argparse
from datetime import datetime, timedelta
from abc import ABC, abstractmethod

# Third-party
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc


# =============================================================================
# 1. IDENTITY GENERATOR — Creates realistic human identities
# =============================================================================

FIRST_NAMES_MALE = [
    "James", "Michael", "Robert", "John", "David", "William", "Richard",
    "Joseph", "Thomas", "Christopher", "Daniel", "Matthew", "Anthony",
    "Mark", "Donald", "Steven", "Paul", "Andrew", "Joshua", "Kenneth",
    "Kevin", "Brian", "George", "Timothy", "Ronald", "Edward", "Jason",
    "Jeffrey", "Ryan", "Jacob", "Gary", "Nicholas", "Eric", "Jonathan",
    "Stephen", "Larry", "Justin", "Scott", "Brandon", "Benjamin",
    "Samuel", "Raymond", "Gregory", "Frank", "Alexander", "Patrick",
    "Jack", "Dennis", "Jerry", "Tyler", "Aaron", "Jose", "Nathan",
    "Henry", "Douglas", "Peter", "Adam", "Zachary", "Nathaniel",
    "Lucas", "Ethan", "Mason", "Logan", "Oliver", "Aiden", "Carter",
    "Elijah", "Caleb", "Isaiah", "Gabriel", "Julian", "Grayson",
    "Wyatt", "Leo", "Jack", "Liam", "Noah", "William", "Owen",
    "Dylan", "Luke", "Ryan", "Adrian", "Connor", "Landon", "Angel",
    "Hunter", "Sebastian", "Xavier", "Austin", "Colton", "Dominic",
    "Josiah", "Bentley", "Kayden", "Carson", "Brooks", "Cooper",
    "Chase", "Ezra", "Axel", "Miles", "Micah", "Santiago", "Ryder",
]

FIRST_NAMES_FEMALE = [
    "Mary", "Patricia", "Jennifer", "Linda", "Barbara", "Elizabeth",
    "Susan", "Jessica", "Sarah", "Karen", "Lisa", "Nancy", "Betty",
    "Margaret", "Sandra", "Ashley", "Dorothy", "Kimberly", "Emily",
    "Donna", "Michelle", "Carol", "Amanda", "Melissa", "Deborah",
    "Stephanie", "Rebecca", "Sharon", "Laura", "Cynthia", "Kathleen",
    "Amy", "Angela", "Shirley", "Anna", "Brenda", "Pamela", "Emma",
    "Nicole", "Helen", "Samantha", "Katherine", "Christine", "Debra",
    "Rachel", "Carolyn", "Janet", "Catherine", "Maria", "Heather",
    "Diane", "Ruth", "Julie", "Olivia", "Joyce", "Virginia", "Victoria",
    "Kelly", "Lauren", "Christina", "Joan", "Evelyn", "Abigail",
    "Ella", "Avery", "Scarlett", "Grace", "Chloe", "Sophia", "Isabella",
    "Mia", "Charlotte", "Amelia", "Harper", "Evelyn", "Luna", "Aria",
    "Aurora", "Penelope", "Layla", "Riley", "Nora", "Zoey", "Hannah",
    "Lily", "Ellie", "Mila", "Addison", "Maya", "Natalie", "Savannah",
    "Leah", "Brooklyn", "Paisley", "Claire", "Kinsley", "Autumn",
    "Skylar", "Piper", "Madelyn", "Bella", "Genesis", "Sophie",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia",
    "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez",
    "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore",
    "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
    "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres",
    "Nguyen", "Hill", "Flores", "Green", "Adams", "Nelson", "Baker",
    "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts",
    "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker", "Cruz",
    "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales",
    "Murphy", "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan",
    "Cooper", "Peterson", "Bailey", "Reed", "Kelly", "Howard",
    "Ramos", "Kim", "Cox", "Ward", "Richardson", "Watson", "Brooks",
    "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza", "Ruiz",
    "Hughes", "Price", "Alvarez", "Castillo", "Sanders", "Patel",
    "Myers", "Long", "Ross", "Foster", "Jimenez",
]


class Identity:
    """Represents a complete human identity."""
    def __init__(self, first_name, last_name, email, password, birthdate):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.birthdate = birthdate
        self.handle = f"{first_name.lower()}{last_name.lower()}"

    def __repr__(self):
        return (f"Identity({self.first_name} {self.last_name}, "
                f"{self.email}, {self.birthdate})")


class IdentityGenerator:
    """Generates realistic human identities for account creation."""

    def __init__(self):
        self.domains = [
            "gmail.com", "outlook.com", "yahoo.com", "hotmail.com",
            "protonmail.com", "icloud.com", "mail.com", "aol.com",
            "zoho.com", "yandex.com", "gmx.com", "fastmail.com",
        ]

    def _random_birthdate(self, min_age=16, max_age=45):
        """Generate a realistic birthdate making the user old enough."""
        today = datetime.now()
        max_birth = today - timedelta(days=min_age * 365)
        min_birth = today - timedelta(days=max_age * 365)
        random_date = min_birth + timedelta(
            days=random.randint(0, (max_birth - min_birth).days)
        )
        return random_date.strftime("%Y-%m-%d")

    def _random_password(self):
        """Generate a strong, realistic password."""
        length = random.randint(10, 16)
        lower = random.sample("abcdefghijklmnopqrstuvwxyz", random.randint(3, 5))
        upper = random.sample("ABCDEFGHIJKLMNOPQRSTUVWXYZ", random.randint(2, 4))
        digits = random.sample("0123456789", random.randint(2, 4))
        specials = random.sample("!@#$%^&*_+-=<>?", random.randint(1, 3))
        all_chars = lower + upper + digits + specials
        random.shuffle(all_chars)
        return "".join(all_chars)

    def _generate_email(self, first_name, last_name):
        """Generate a realistic email address."""
        styles = [
            lambda fn, ln: f"{fn.lower()}.{ln.lower()}{random.randint(10, 999)}",
            lambda fn, ln: f"{fn.lower()}{ln.lower()}{random.randint(100, 9999)}",
            lambda fn, ln: f"{fn[:3].lower()}{ln.lower()}{random.randint(10, 99)}",
            lambda fn, ln: f"{fn.lower()}_{random.choice(['official', 'real', 'hello', 'hey', 'hi', 'yo'])}{random.randint(1, 99)}",
            lambda fn, ln: f"{fn.lower()}{random.randint(1000, 99999)}",
            lambda fn, ln: f"{ln.lower()}{fn[:2].lower()}{random.randint(100, 999)}",
            lambda fn, ln: f"{random.choice(['mr', 'ms', 'hey', 'its', 'the'])}{fn.lower()}{random.randint(10, 999)}",
            lambda fn, ln: f"{fn.lower()}.{random.randint(10, 99)}.{ln.lower()}",
            lambda fn, ln: f"{fn[:4].lower()}.{ln[:4].lower()}.{random.randint(100, 999)}",
            lambda fn, ln: f"{fn.lower()}{random.choice(['lol', 'xd', 'fr', 'bro', 'fam'])}{random.randint(10, 99)}",
        ]
        style = random.choice(styles)
        username = style(first_name, last_name)
        domain = random.choice(self.domains)
        return f"{username}@{domain}"

    def generate(self):
        """Generate a complete random identity."""
        gender = random.choice(["male", "female"])
        if gender == "male":
            first_name = random.choice(FIRST_NAMES_MALE)
        else:
            first_name = random.choice(FIRST_NAMES_FEMALE)
        last_name = random.choice(LAST_NAMES)
        email = self._generate_email(first_name, last_name)
        password = self._random_password()
        birthdate = self._random_birthdate()
        return Identity(first_name, last_name, email, password, birthdate)

    def generate_bulk(self, count):
        """Generate multiple identities."""
        return [self.generate() for _ in range(count)]


# =============================================================================
# 2. COOKIE MANAGER — Handles cookie persistence
# =============================================================================

class CookieManager:
    """Manages saving and loading browser cookies for account sessions."""

    def __init__(self, cookie_dir="cookies"):
        self.cookie_dir = cookie_dir
        os.makedirs(self.cookie_dir, exist_ok=True)

    def _cookie_path(self, identifier):
        """Get the file path for a given identifier's cookies."""
        safe_name = re.sub(r'[^a-zA-Z0-9]', '_', identifier)
        return os.path.join(self.cookie_dir, f"{safe_name}.pkl")

    def save_cookies(self, driver, identifier):
        """Save current browser cookies to disk."""
        try:
            cookies = driver.get_cookies()
            path = self._cookie_path(identifier)
            with open(path, "wb") as f:
                pickle.dump(cookies, f)
            logging.info(f"Cookies saved for {identifier} ({len(cookies)} cookies)")
            return True
        except Exception as e:
            logging.error(f"Failed to save cookies: {e}")
            return False

    def load_cookies(self, driver, identifier):
        """Load cookies from disk into the browser."""
        path = self._cookie_path(identifier)
        if not os.path.exists(path):
            logging.warning(f"No cookies found for {identifier}")
            return False
        try:
            with open(path, "rb") as f:
                cookies = pickle.load(f)
            for cookie in cookies:
                try:
                    driver.add_cookie(cookie)
                except Exception:
                    pass
            logging.info(f"Cookies loaded for {identifier} ({len(cookies)} cookies)")
            return True
        except Exception as e:
            logging.error(f"Failed to load cookies: {e}")
            return False

    def has_cookies(self, identifier):
        """Check if cookies exist for an identifier."""
        return os.path.exists(self._cookie_path(identifier))

    def list_saved(self):
        """List all saved cookie files."""
        if not os.path.exists(self.cookie_dir):
            return []
        return [
            f.replace(".pkl", "")
            for f in os.listdir(self.cookie_dir)
            if f.endswith(".pkl")
        ]


# =============================================================================
# 3. ACCOUNT STORAGE — Persists created accounts to disk
# =============================================================================

class AccountStorage:
    """Stores and retrieves created accounts from a JSON file."""

    def __init__(self, output_file="accounts.json"):
        self.output_file = output_file

    def load_existing(self):
        """Load existing accounts from the output file."""
        if not os.path.exists(self.output_file):
            return []
        try:
            with open(self.output_file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_account(self, account_data):
        """Append a single account to the storage file."""
        accounts = self.load_existing()
        accounts.append(account_data)
        with open(self.output_file, "w") as f:
            json.dump(accounts, f, indent=2)
        logging.info(f"Account saved to {self.output_file}")

    def get_valid_accounts(self):
        """Return only validated accounts."""
        return [a for a in self.load_existing() if a.get("valid")]

    def get_invalid_accounts(self):
        """Return accounts that failed validation."""
        return [a for a in self.load_existing() if not a.get("valid")]

    def count(self):
        """Return total number of stored accounts."""
        return len(self.load_existing())


# =============================================================================
# 4. BROWSER MANAGER — Handles the undetected Chrome browser
# =============================================================================

class BrowserManager:
    """Manages the undetected Chrome browser instance."""

    def __init__(self, headless=False, proxy=None):
        self.headless = headless
        self.proxy = proxy
        self.driver = None

    def _get_random_user_agent(self):
        """Return a realistic modern Chrome user agent."""
        chrome_versions = [
            "122.0.0.0", "123.0.0.0", "124.0.0.0",
            "125.0.0.0", "126.0.0.0", "127.0.0.0",
        ]
        version = random.choice(chrome_versions)
        platform = random.choice([
            "Windows NT 10.0; Win64; x64",
            "Windows NT 10.0; Win64; x64",
            "Macintosh; Intel Mac OS X 10_15_7",
        ])
        return (
            f"Mozilla/5.0 ({platform}) AppleWebKit/537.36 "
            f"(KHTML, like Gecko) Chrome/{version} Safari/537.36"
        )

    def start(self):
        """Initialize and return the undetected Chrome driver."""
        options = uc.ChromeOptions()

        if self.headless:
            options.add_argument("--headless=new")

        if self.proxy:
            options.add_argument(f"--proxy-server={self.proxy}")

        # Spoof a realistic user agent
        user_agent = self._get_random_user_agent()
        options.add_argument(f"--user-agent={user_agent}")

        # Anti-detection flags
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-features=VizDisplayCompositor")
        options.add_argument("--window-size=1920,1080")

        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2,
        }
        options.add_experimental_option("prefs", prefs)
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        self.driver = uc.Chrome(options=options)
        self.driver.execute_cdp_cmd(
            "Page.addScriptToEvaluateOnNewDocument",
            {
                "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
                Object.defineProperty(navigator, 'plugins', {
                    get: () => [1, 2, 3, 4, 5]
                });
                Object.defineProperty(navigator, 'languages', {
                    get: () => ['en-US', 'en']
                });
                """
            },
        )
        self.driver.maximize_window()
        return self.driver

    def stop(self):
        """Close the browser."""
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass

    def new_tab(self):
        """Open a new tab and switch to it."""
        self.driver.execute_script("window.open('about:blank', '_blank');")
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def close_tab(self):
        """Close the current tab and switch back."""
        if len(self.driver.window_handles) > 1:
            self.driver.close()
            self.driver.switch_to.window(self.driver.window_handles[-1])


# =============================================================================
# 5. HUMAN BEHAVIOR SIMULATOR
# =============================================================================

class HumanBehavior:
    """Simulates realistic human browsing patterns."""

    @staticmethod
    def random_delay(min_sec=0.3, max_sec=2.0):
        """Sleep for a random duration to simulate human pause."""
        time.sleep(random.uniform(min_sec, max_sec))

    @staticmethod
    def type_like_human(element, text, min_delay=0.02, max_delay=0.12):
        """Type text character by character with variable delays."""
        # Sometimes pause before starting
        HumanBehavior.random_delay(0.2, 0.6)
        element.clear()
        for char in text:
            element.send_keys(char)
            time.sleep(random.uniform(min_delay, max_delay))
        # Brief pause after typing
        HumanBehavior.random_delay(0.1, 0.3)

    @staticmethod
    def click_like_human(driver, element):
        """Move the mouse naturally and click."""
        try:
            actions = ActionChains(driver)
            actions.move_to_element(element)
            actions.pause(random.uniform(0.1, 0.3))
            actions.click()
            actions.perform()
        except Exception:
            try:
                driver.execute_script("arguments[0].click();", element)
            except Exception:
                pass
        HumanBehavior.random_delay(0.5, 1.5)

    @staticmethod
    def random_scroll(driver):
        """Perform a random scroll to simulate human reading."""
        try:
            scroll_amount = random.randint(100, 800)
            driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
            HumanBehavior.random_delay(0.3, 1.0)
            # Sometimes scroll back up a bit
            if random.random() < 0.3:
                driver.execute_script(
                    f"window.scrollBy(0, {-scroll_amount // 2});"
                )
                HumanBehavior.random_delay(0.2, 0.5)
        except Exception:
            pass

    @staticmethod
    def simulate_browsing(driver, duration_range=(2, 6)):
        """Simulate a short browsing session on the current page."""
        end_time = time.time() + random.uniform(*duration_range)
        actions = [
            lambda: HumanBehavior.random_scroll(driver),
            lambda: HumanBehavior.random_delay(0.5, 2.0),
            lambda: driver.execute_script(
                f"window.scrollTo(0, {random.randint(200, 1500)});"
            ),
        ]
        while time.time() < end_time:
            random.choice(actions)()


# =============================================================================
# 6. VALENHART PIRO — Main Account Generator
# =============================================================================

class ValenhartPiro:
    """VALENHART PIRO - TikTok Account Generator.

    Creates TikTok accounts with human-like behavior,
    saves cookies, and validates the created accounts.
    """

    def __init__(self, headless=False, proxy=None, output_file="accounts.json"):
        self.logger = logging.getLogger("ValenhartPiro")
        self.logger.setLevel(logging.INFO)
        if not self.logger.handlers:
            ch = logging.StreamHandler()
            ch.setFormatter(logging.Formatter(
                "[%(asctime)s] %(levelname)s - %(message)s",
                datefmt="%H:%M:%S"
            ))
            self.logger.addHandler(ch)

        self.identity_gen = IdentityGenerator()
        self.cookie_mgr = CookieManager()
        self.storage = AccountStorage(output_file)
        self.browser_mgr = BrowserManager(headless=headless, proxy=proxy)
        self.driver = self.browser_mgr.start()
        self.bh = HumanBehavior()

    def _human_delay(self, min_s=0.3, max_s=2.0):
        """Convenience wrapper for human delay."""
        self.bh.random_delay(min_s, max_s)

    def _fill_input_field(self, element, text):
        """Human-like typing into a field."""
        self._human_delay(0.2, 0.6)
        element.clear()
        for char in text:
            element.send_keys(char)
            time.sleep(random.uniform(0.02, 0.12))

    def _click_button(self, element):
        """Human-like click on an element."""
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(element)
            actions.pause(random.uniform(0.1, 0.3))
            actions.click()
            actions.perform()
            self._human_delay(0.5, 1.5)
        except Exception:
            try:
                self.driver.execute_script("arguments[0].click();", element)
                self._human_delay(0.5, 1.5)
            except Exception as e:
                self.logger.error(f"Click failed: {e}")

    def _handle_birthdate_picker(self, birthdate):
        """Fill in the birthdate select fields."""
        parts = birthdate.split("-")
        year, month, day = parts[0], parts[1], parts[2]

        selectors = {
            "month": [
                "select[aria-label*='Month']",
                "select[aria-label*='month']",
                "select[data-e2e*='month']",
                "select[name*='month']",
                "select#birth-month",
                "//select[contains(@aria-label,'onth')]",
            ],
            "day": [
                "select[aria-label*='Day']",
                "select[aria-label*='day']",
                "select[data-e2e*='day']",
                "select[name*='day']",
                "select#birth-day",
                "//select[contains(@aria-label,'ay')]",
            ],
            "year": [
                "select[aria-label*='Year']",
                "select[aria-label*='year']",
                "select[data-e2e*='year']",
                "select[name*='year']",
                "select#birth-year",
                "//select[contains(@aria-label,'ear')]",
            ],
        }

        labels = {"month": month, "day": day, "year": year}
        for field, label in [("month", int(month)), ("day", int(day)), ("year", year)]:
            for sel in selectors[field]:
                try:
                    by_func = By.XPATH if sel.startswith("//") else By.CSS_SELECTOR
                    elem = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((by_func, sel))
                    )
                    self._click_button(elem)
                    opt_sel = Select(elem)
                    opt_sel.select_by_value(str(label))
                    self._human_delay(0.2, 0.4)
                    break
                except Exception:
                    continue
            else:
                self.logger.warning(
                    f"Could not find {field} selector for value {label}"
                )

    def _generate_random_username(self, first_name, last_name, handle):
        """Generate a TikTok-style username from identity info."""
        styles = [
            lambda fn, ln, _: f"{fn.lower()}{ln.lower()}{random.randint(10, 999)}",
            lambda fn, ln, _: f"{fn.lower()}.{ln.lower()}",
            lambda fn, ln, _: f"{fn.lower()}_{random.randint(100, 9999)}",
            lambda fn, ln, _: f"{fn.lower()}{random.randint(1000, 99999)}",
            lambda fn, ln, _: f"{fn[:3].lower()}{ln[:3].lower()}{random.randint(10, 999)}",
            lambda fn, ln, _: f"{fn.lower()}{random.choice(['xo', 'lol', 'wtv', 'fr', 'bro'])}{random.randint(10, 99)}",
            lambda fn, ln, h: f"{h.replace(' ', '').lower()}{random.randint(10, 9999)}",
            lambda fn, ln, _: f"{ln.lower()}{fn[:2].lower()}{random.randint(100, 999)}",
            lambda fn, ln, _: f"{random.choice(['itz', 're', 'im', 'mr', 'ms'])}{fn.lower()}{random.randint(10, 999)}",
            lambda fn, ln, _: f"{fn.lower()}{random.choice(['_v2', '_real', '_offical', '_13', '_23'])}",
        ]
        style = random.choice(styles)
        return style(first_name, last_name, handle)

    def _random_scroll(self):
        """Simulate human-like random scrolling."""
        try:
            scroll_amount = random.randint(100, 800)
            self.driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
            self._human_delay(0.3, 1.0)
            if random.random() < 0.3:
                self.driver.execute_script(f"window.scrollBy(0, {-scroll_amount // 2});")
                self._human_delay(0.2, 0.5)
        except Exception:
            pass

    def _simulate_browsing_behavior(self):
        """Simulate natural browsing before hitting signup."""
        actions = [
            lambda: self._random_scroll(),
            lambda: self.driver.execute_script(
                f"window.scrollTo(0, {random.randint(200, 1500)});"
            ),
            lambda: time.sleep(random.uniform(0.5, 2.0)),
        ]
        random.shuffle(actions)
        for action in actions:
            action()
            self._human_delay(0.5, 2.0)

    def _random_cookie_spoof(self):
        """Inject realistic browser cookie fingerprints."""
        spoof_cookies = [
            {"name": "tt_chain_token", "value": "v1_" + secrets.token_hex(16)},
            {"name": "tt_csrf_token", "value": secrets.token_hex(24)},
            {"name": "tt_webid", "value": str(int(time.time() * 1000)) + str(random.randint(10000, 99999))},
            {"name": "tt_webid_v2", "value": str(int(time.time() * 1000)) + str(random.randint(10000, 99999))},
        ]
        for cookie in spoof_cookies:
            try:
                self.driver.add_cookie(cookie)
            except Exception:
                pass

    def _is_blocked(self):
        """Check if TikTok is showing a block/challenge page."""
        try:
            page_text = self.driver.page_source.lower()
            indicators = [
                "verify", "challenge", "unusual traffic", "automated",
                "captcha", "not a robot", "security check", "enable cookies",
                "sorry", "blocked", "rate limit", "too many requests",
                "robot or automated",
            ]
            for indicator in indicators:
                if indicator in page_text:
                    return True
            return False
        except Exception:
            return True

    def _handle_captcha(self):
        """Try to detect and wait for manual captcha solving."""
        try:
            page_text = self.driver.page_source.lower()
            captcha_terms = ["captcha", "verify", "challenge", "not a robot"]
            if any(term in page_text for term in captcha_terms):
                self.logger.warning(
                    "CAPTCHA detected! You have 60 seconds to solve it manually..."
                )
                for i in range(60, 0, -1):
                    if i % 10 == 0 or i <= 5:
                        self.logger.info(f"Waiting... {i}s remaining")
                    time.sleep(1)
                    page_text = self.driver.page_source.lower()
                    if not any(term in page_text for term in captcha_terms):
                        self.logger.info("CAPTCHA solved!")
                        return True
                self.logger.error("CAPTCHA not solved in time.")
                return False
        except Exception:
            return False

    def create_account(self, identity=None):
        """Main workflow: create a single TikTok account."""
        if identity is None:
            identity = self.identity_gen.generate()
            self.logger.info(
                f"Generated identity: {identity.first_name} {identity.last_name}, "
                f"{identity.birthdate}, {identity.email}"
            )

        username = self._generate_random_username(
            identity.first_name, identity.last_name, identity.handle
        )

        self.logger.info(f"Username: {username}")
        self.logger.info(f"Password: {identity.password}")

        try:
            self.logger.info("Navigating to TikTok...")
            self.driver.get("https://www.tiktok.com")
            self._simulate_browsing_behavior()

            self.logger.info("Navigating to signup page...")
            self.driver.get("https://www.tiktok.com/signup")
            self._human_delay(2, 4)

            if self._is_blocked():
                self.logger.warning("Blocked on signup page!")
                self._handle_captcha()
                if self._is_blocked():
                    self.logger.error("Still blocked after captcha.")
                    return None

            # Click "Use phone / email" option
            email_options = [
                "//div[contains(text(),'phone') or contains(text(),'email') or contains(text(),'Phone') or contains(text(),'Email')]",
                "//span[contains(text(),'phone') or contains(text(),'email')]",
                "//a[contains(@href,'email')]",
                "button:has-text('email')",
                "//div[contains(@class,'signup')]//div[contains(text(),'mail')]",
            ]
            clicked = False
            for sel in email_options:
                try:
                    elem = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, sel))
                    )
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", elem)
                    self._click_button(elem)
                    clicked = True
                    self._human_delay(1, 2)
                    break
                except Exception:
                    continue

            if not clicked:
                self.logger.warning(
                    "Could not find email/phone button, "
                    "trying 'Use email' fallback..."
                )
                try:
                    buttons = self.driver.find_elements(By.TAG_NAME, "button")
                    for btn in buttons:
                        text = btn.text.lower()
                        if "email" in text or "phone" in text or "mail" in text:
                            self._click_button(btn)
                            self._human_delay(1, 2)
                            break
                except Exception:
                    pass

            # Wait for the email/password form
            self._human_delay(1, 3)

            # --- FILL EMAIL ---
            email_field = None
            email_selectors = [
                "//input[@type='text' and contains(@placeholder,'mail')]",
                "//input[@type='email']",
                "//input[contains(@placeholder,'Email')]",
                "//input[contains(@placeholder,'email')]",
                "//input[contains(@name,'email')]",
                "//input[contains(@id,'email')]",
                "input:not([type='hidden']):not([type='password'])",
            ]
            for sel in email_selectors:
                try:
                    if sel.startswith("//"):
                        email_field = WebDriverWait(self.driver, 3).until(
                            EC.presence_of_element_located((By.XPATH, sel))
                        )
                    else:
                        email_field = WebDriverWait(self.driver, 3).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, sel))
                        )
                    if email_field:
                        break
                except Exception:
                    continue

            if email_field:
                self._human_delay(1, 2)
                self._fill_input_field(email_field, identity.email)
                self.logger.info(f"Email entered: {identity.email}")
            else:
                self.logger.error("Could not locate email field!")
                self._dump_page_source()

            # --- FILL PASSWORD ---
            password_field = None
            password_selectors = [
                "//input[@type='password']",
                "//input[contains(@placeholder,'assword')]",
                "//input[contains(@placeholder,'Password')]",
                "//input[contains(@name,'password')]",
                "//input[contains(@id,'password')]",
            ]
            for sel in password_selectors:
                try:
                    if sel.startswith("//"):
                        password_field = WebDriverWait(self.driver, 3).until(
                            EC.element_to_be_clickable((By.XPATH, sel))
                        )
                    else:
                        password_field = WebDriverWait(self.driver, 3).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, sel))
                        )
                    if password_field:
                        break
                except Exception:
                    continue

            if password_field:
                self._human_delay(0.5, 1.5)
                self._fill_input_field(password_field, identity.password)
                self.logger.info("Password entered")
            else:
                self.logger.error("Could not locate password field!")
                self._dump_page_source()

            # --- FILL USERNAME (if field exists) ---
            username_selectors = [
                "//input[contains(@placeholder,'username')]",
                "//input[contains(@placeholder,'Username')]",
                "//input[contains(@name,'username')]",
                "//input[contains(@autocomplete,'username')]",
            ]
            for sel in username_selectors:
                try:
                    if sel.startswith("//"):
                        uname_field = self.driver.find_element(By.XPATH, sel)
                    else:
                        uname_field = self.driver.find_element(By.CSS_SELECTOR, sel)
                    if uname_field and uname_field.is_displayed():
                        self._human_delay(0.5, 1.5)
                        self._fill_input_field(uname_field, username)
                        self.logger.info(f"Username entered: {username}")
                        break
                except Exception:
                    continue

            # --- FILL BIRTHDATE ---
            self._handle_birthdate_picker(identity.birthdate)

            # Click submit
            self._human_delay(0.5, 1.5)

            submit_selectors = [
                "//button[contains(text(),'Next')]",
                "//button[contains(text(),'Sign up')]",
                "//button[contains(text(),'Sign')]",
                "//button[contains(text(),'Create')]",
                "//button[contains(@type,'submit')]",
                "//button[contains(@data-e2e,'submit')]",
                "//button[contains(@class,'submit')]",
            ]
            for sel in submit_selectors:
                try:
                    submit_btn = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, sel))
                    )
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView(true);", submit_btn
                    )
                    self._click_button(submit_btn)
                    self.logger.info("Clicked submit button")
                    break
                except Exception:
                    continue

            # Wait for account creation to process
            self.logger.info("Waiting for account creation to process...")
            self._human_delay(3, 6)

            # Check for captcha after submission
            self._handle_captcha()

            # Wait a bit more for redirect/confirmation
            self._human_delay(3, 5)

            # --- SAVE COOKIES ---
            self.cookie_mgr.save_cookies(self.driver, identity.email)

            # --- VALIDATE ACCOUNT ---
            is_valid = self.validate_account()

            # --- STORE ACCOUNT ---
            account_data = {
                "email": identity.email,
                "password": identity.password,
                "username": username,
                "first_name": identity.first_name,
                "last_name": identity.last_name,
                "birthdate": identity.birthdate,
                "handle": identity.handle,
                "valid": is_valid,
                "created_at": datetime.now().isoformat(),
                "user_agent": self.driver.execute_script("return navigator.userAgent"),
            }
            self.storage.save_account(account_data)
            self.logger.info(f"Account {'✓ VALID' if is_valid else '✗ INVALID'}")

            if is_valid:
                return account_data
            return None

        except Exception as e:
            self.logger.error(f"Account creation failed: {e}")
            self._dump_page_source()
            return None

    def validate_account(self):
        """Check if the account was successfully created by verifying login state."""
        try:
            self._human_delay(2, 4)
            current_url = self.driver.current_url.lower()

            # Success indicators
            success_urls = [
                "foryou", "home", "/feed", "https://www.tiktok.com/@",
                "settings", "onboarding",
            ]
            for url_sig in success_urls:
                if url_sig in current_url:
                    self.logger.info(f"Account valid - redirected to: {current_url}")
                    return True

            # Check for logged-in UI elements
            logged_in_selectors = [
                "//div[contains(@data-e2e,'nav-user')]",
                "//a[contains(@href,'/@')]",
                "//div[contains(@class,'user')]",
                "//img[contains(@alt,'avatar')]",
                "//span[contains(@class,'username')]",
                "//div[contains(@class,'UserHeader')]",
            ]
            for sel in logged_in_selectors:
                try:
                    elem = self.driver.find_element(By.XPATH, sel)
                    if elem and elem.is_displayed():
                        self.logger.info("Account valid - found logged-in UI element")
                        return True
                except Exception:
                    continue

            # Check cookies for session tokens
            for cookie in self.driver.get_cookies():
                name = cookie.get("name", "").lower()
                if any(kw in name for kw in ["session", "sid", "token", "auth", "login", "pass"]):
                    self.logger.info("Account valid - found session cookie")
                    return True

            # Check page source for login success indicators
            page_source = self.driver.page_source.lower()
            success_indicators = [
                "logout", "log out", "sign out", "upload", "create video",
                "profile", "foryou", "following",
            ]
            for indicator in success_indicators:
                if indicator in page_source:
                    self.logger.info(f"Account valid - found '{indicator}' in page")
                    return True

            self.logger.warning(f"Account may be invalid - URL: {current_url}")
            return False

        except Exception as e:
            self.logger.error(f"Validation error: {e}")
            return False

    def _dump_page_source(self):
        """Save the current page source for debugging."""
        try:
            dump_dir = "dumps"
            os.makedirs(dump_dir, exist_ok=True)
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(dump_dir, f"page_dump_{ts}.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.driver.page_source)
            self.logger.info(f"Page source dumped to {path}")
            ss_path = os.path.join(dump_dir, f"screenshot_{ts}.png")
            self.driver.save_screenshot(ss_path)
            self.logger.info(f"Screenshot saved to {ss_path}")
        except Exception as e:
            self.logger.error(f"Dump failed: {e}")

    def close(self):
        """Clean shutdown of the browser."""
        try:
            self.driver.quit()
            self.logger.info("Browser closed.")
        except Exception:
            pass


# =============================================================================
# 7. CLI ENTRY POINT
# =============================================================================

def banner():
    """Display the VALENHART PIRO banner."""
    print("""
╔══════════════════════════════════════════════════╗
║              VALENHART PIRO v1.0                ║
║         TikTok Account Generator                ║
║    "as if it was normal humans that created it" ║
╚══════════════════════════════════════════════════╝
    """)


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="VALENHART PIRO - TikTok Account Generator"
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of accounts to create (default: 1)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode",
    )
    parser.add_argument(
        "--proxy",
        type=str,
        help="Proxy address (e.g., http://user:pass@ip:port)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="accounts.json",
        help="Output file for accounts (default: accounts.json)",
    )
    parser.add_argument(
        "--delay",
        type=int,
        default=15,
        help="Delay between accounts in seconds (default: 15)",
    )
    parser.add_argument(
        "--no-banner",
        action="store_true",
        help="Skip showing the banner",
    )

    args = parser.parse_args()

    if not args.no_banner:
        banner()

    print(f"[+] Target: {args.count} account(s)")
    if args.headless:
        print("[+] Mode: Headless")
    if args.proxy:
        print(f"[+] Proxy: {args.proxy}")
    print(f"[+] Output: {args.output}")
    print()

    generator = ValenhartPiro(
        headless=args.headless,
        proxy=args.proxy,
        output_file=args.output,
    )

    try:
        for i in range(1, args.count + 1):
            print(f"\n{'='*50}")
            print(f"  Account {i} of {args.count}")
            print(f"{'='*50}")

            result = generator.create_account()
            if result:
                print(f"\n  ✅ Account created!")
                print(f"     Email:    {result['email']}")
                print(f"     Password: {result['password']}")
                print(f"     Username: {result['username']}")
                print(f"     Name:     {result['first_name']} {result['last_name']}")
                print(f"     DOB:      {result['birthdate']}")
            else:
                print(f"\n  ❌ Account creation failed or invalid.")

            if i < args.count:
                delay = args.delay + random.randint(-5, 5)
                print(f"\n  Waiting {delay}s before next account...")
                time.sleep(max(1, delay))

    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user. Exiting...")
    finally:
        generator.close()

    print(f"\n[+] All accounts saved to: {args.output}")
    print("[+] Done.")


if __name__ == "__main__":
    main()
