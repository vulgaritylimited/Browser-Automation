"""
Browser Automation - Automated login and data extraction from authenticated portals
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.options import Options
import time
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
import pickle


class BrowserAutomation:
    """Base class for browser automation"""
    
    def __init__(self, headless: bool = False, timeout: int = 10):
        """
        Initialize browser automation
        
        Args:
            headless: Run browser in headless mode
            timeout: Default timeout for element waits
        """
        self.timeout = timeout
        self.driver = self._setup_driver(headless)
        self.wait = WebDriverWait(self.driver, timeout)
        self.session_file = 'session_cookies.pkl'
    
    def _setup_driver(self, headless: bool) -> webdriver.Chrome:
        """Setup Chrome driver with options"""
        options = Options()
        
        if headless:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        # Disable automation flags
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        driver = webdriver.Chrome(options=options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return driver
    
    def navigate_to(self, url: str):
        """Navigate to URL"""
        print(f"Navigating to: {url}")
        self.driver.get(url)
        time.sleep(2)
    
    def find_element(self, by: By, value: str, timeout: Optional[int] = None):
        """Find element with wait"""
        wait_time = timeout or self.timeout
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            print(f"Element not found: {value}")
            return None
    
    def find_elements(self, by: By, value: str) -> List:
        """Find multiple elements"""
        try:
            return self.driver.find_elements(by, value)
        except NoSuchElementException:
            return []
    
    def click_element(self, by: By, value: str, timeout: Optional[int] = None):
        """Click element"""
        element = self.find_element(by, value, timeout)
        if element:
            try:
                element.click()
                time.sleep(1)
                return True
            except Exception as e:
                print(f"Error clicking element: {e}")
                return False
        return False
    
    def input_text(self, by: By, value: str, text: str, clear: bool = True):
        """Input text into element"""
        element = self.find_element(by, value)
        if element:
            try:
                if clear:
                    element.clear()
                element.send_keys(text)
                time.sleep(0.5)
                return True
            except Exception as e:
                print(f"Error inputting text: {e}")
                return False
        return False
    
    def get_text(self, by: By, value: str) -> Optional[str]:
        """Get text from element"""
        element = self.find_element(by, value)
        return element.text if element else None
    
    def get_attribute(self, by: By, value: str, attribute: str) -> Optional[str]:
        """Get attribute from element"""
        element = self.find_element(by, value)
        return element.get_attribute(attribute) if element else None
    
    def wait_for_element(self, by: By, value: str, timeout: Optional[int] = None) -> bool:
        """Wait for element to be present"""
        wait_time = timeout or self.timeout
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_url_change(self, current_url: str, timeout: Optional[int] = None) -> bool:
        """Wait for URL to change"""
        wait_time = timeout or self.timeout
        try:
            WebDriverWait(self.driver, wait_time).until(
                lambda driver: driver.current_url != current_url
            )
            return True
        except TimeoutException:
            return False
    
    def scroll_to_element(self, by: By, value: str):
        """Scroll to element"""
        element = self.find_element(by, value)
        if element:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)
    
    def scroll_to_bottom(self):
        """Scroll to bottom of page"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
    
    def take_screenshot(self, filename: str):
        """Take screenshot"""
        self.driver.save_screenshot(filename)
        print(f"Screenshot saved: {filename}")
    
    def save_session(self):
        """Save cookies for session persistence"""
        with open(self.session_file, 'wb') as f:
            pickle.dump(self.driver.get_cookies(), f)
        print("Session saved")
    
    def load_session(self) -> bool:
        """Load saved session"""
        if os.path.exists(self.session_file):
            try:
                with open(self.session_file, 'rb') as f:
                    cookies = pickle.load(f)
                for cookie in cookies:
                    self.driver.add_cookie(cookie)
                print("Session loaded")
                return True
            except Exception as e:
                print(f"Error loading session: {e}")
                return False
        return False
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            print("Browser closed")


class LoginAutomation(BrowserAutomation):
    """Automated login handling"""
    
    def login_with_credentials(
        self,
        url: str,
        username: str,
        password: str,
        username_selector: str,
        password_selector: str,
        submit_selector: str,
        success_indicator: Optional[str] = None
    ) -> bool:
        """
        Generic login automation
        
        Args:
            url: Login page URL
            username: Username/email
            password: Password
            username_selector: CSS selector for username field
            password_selector: CSS selector for password field
            submit_selector: CSS selector for submit button
            success_indicator: CSS selector to verify successful login
        
        Returns:
            True if login successful
        """
        print(f"\n{'='*50}")
        print("Starting login process...")
        print(f"{'='*50}")
        
        # Navigate to login page
        self.navigate_to(url)
        
        # Try to load existing session
        if self.load_session():
            self.driver.refresh()
            time.sleep(2)
            
            # Check if already logged in
            if success_indicator and self.wait_for_element(By.CSS_SELECTOR, success_indicator, timeout=5):
                print("✓ Already logged in (session restored)")
                return True
        
        # Enter username
        print("Entering username...")
        if not self.input_text(By.CSS_SELECTOR, username_selector, username):
            print("✗ Failed to enter username")
            return False
        
        # Enter password
        print("Entering password...")
        if not self.input_text(By.CSS_SELECTOR, password_selector, password):
            print("✗ Failed to enter password")
            return False
        
        # Click submit
        print("Clicking submit button...")
        current_url = self.driver.current_url
        if not self.click_element(By.CSS_SELECTOR, submit_selector):
            print("✗ Failed to click submit")
            return False
        
        # Wait for login to complete
        time.sleep(3)
        
        # Verify login success
        if success_indicator:
            if self.wait_for_element(By.CSS_SELECTOR, success_indicator, timeout=10):
                print("✓ Login successful!")
                self.save_session()
                return True
            else:
                print("✗ Login failed - success indicator not found")
                return False
        else:
            # Check if URL changed
            if self.driver.current_url != current_url:
                print("✓ Login successful (URL changed)")
                self.save_session()
                return True
            else:
                print("⚠ Login status unclear")
                return False
    
    def login_with_oauth(self, url: str, provider: str = 'google') -> bool:
        """
        Handle OAuth login (requires manual intervention)
        
        Args:
            url: Login page URL
            provider: OAuth provider (google, facebook, etc.)
        
        Returns:
            True if login successful
        """
        print(f"\n{'='*50}")
        print(f"OAuth login with {provider}")
        print(f"{'='*50}")
        
        self.navigate_to(url)
        
        print("\n⚠ OAuth login requires manual intervention")
        print("Please complete the login process in the browser window")
        print("Press Enter when login is complete...")
        input()
        
        self.save_session()
        return True


class DataExtractor(BrowserAutomation):
    """Extract data from authenticated pages"""
    
    def extract_table_data(self, table_selector: str) -> List[Dict[str, Any]]:
        """Extract data from HTML table"""
        print(f"\nExtracting table data: {table_selector}")
        
        table = self.find_element(By.CSS_SELECTOR, table_selector)
        if not table:
            print("✗ Table not found")
            return []
        
        data = []
        
        # Get headers
        headers = []
        header_elements = table.find_elements(By.CSS_SELECTOR, 'thead th, thead td')
        if not header_elements:
            header_elements = table.find_elements(By.CSS_SELECTOR, 'tr:first-child th, tr:first-child td')
        
        for header in header_elements:
            headers.append(header.text.strip())
        
        # Get rows
        rows = table.find_elements(By.CSS_SELECTOR, 'tbody tr')
        if not rows:
            rows = table.find_elements(By.CSS_SELECTOR, 'tr')[1:]  # Skip header row
        
        for row in rows:
            cells = row.find_elements(By.CSS_SELECTOR, 'td, th')
            if cells:
                row_data = {}
                for i, cell in enumerate(cells):
                    header = headers[i] if i < len(headers) else f'column_{i}'
                    row_data[header] = cell.text.strip()
                data.append(row_data)
        
        print(f"✓ Extracted {len(data)} rows")
        return data
    
    def extract_list_items(self, list_selector: str, item_selector: str) -> List[str]:
        """Extract list items"""
        print(f"\nExtracting list items: {list_selector}")
        
        container = self.find_element(By.CSS_SELECTOR, list_selector)
        if not container:
            print("✗ List container not found")
            return []
        
        items = container.find_elements(By.CSS_SELECTOR, item_selector)
        data = [item.text.strip() for item in items if item.text.strip()]
        
        print(f"✓ Extracted {len(data)} items")
        return data
    
    def extract_form_data(self, form_selector: str) -> Dict[str, str]:
        """Extract data from form fields"""
        print(f"\nExtracting form data: {form_selector}")
        
        form = self.find_element(By.CSS_SELECTOR, form_selector)
        if not form:
            print("✗ Form not found")
            return {}
        
        data = {}
        
        # Extract input fields
        inputs = form.find_elements(By.CSS_SELECTOR, 'input, textarea, select')
        for input_field in inputs:
            name = input_field.get_attribute('name') or input_field.get_attribute('id')
            value = input_field.get_attribute('value') or input_field.text
            if name:
                data[name] = value
        
        print(f"✓ Extracted {len(data)} fields")
        return data
    
    def extract_custom_data(self, selectors: Dict[str, str]) -> Dict[str, Any]:
        """
        Extract data using custom selectors
        
        Args:
            selectors: Dict mapping field names to CSS selectors
        
        Returns:
            Extracted data
        """
        print(f"\nExtracting custom data ({len(selectors)} fields)")
        
        data = {}
        for field_name, selector in selectors.items():
            element = self.find_element(By.CSS_SELECTOR, selector)
            if element:
                data[field_name] = element.text.strip()
            else:
                data[field_name] = None
        
        print(f"✓ Extracted data for {len([v for v in data.values() if v])} fields")
        return data
    
    def extract_paginated_data(
        self,
        data_selector: str,
        next_button_selector: str,
        max_pages: int = 10
    ) -> List[Any]:
        """Extract data from paginated content"""
        print(f"\nExtracting paginated data (max {max_pages} pages)")
        
        all_data = []
        page = 1
        
        while page <= max_pages:
            print(f"Processing page {page}...")
            
            # Extract data from current page
            elements = self.find_elements(By.CSS_SELECTOR, data_selector)
            page_data = [elem.text.strip() for elem in elements if elem.text.strip()]
            all_data.extend(page_data)
            
            print(f"  Found {len(page_data)} items")
            
            # Try to go to next page
            next_button = self.find_element(By.CSS_SELECTOR, next_button_selector, timeout=3)
            if not next_button or not next_button.is_enabled():
                print("  No more pages")
                break
            
            next_button.click()
            time.sleep(2)
            page += 1
        
        print(f"✓ Total items extracted: {len(all_data)}")
        return all_data


class PortalAutomation:
    """Complete portal automation workflow"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize portal automation
        
        Args:
            config: Configuration dict with login and extraction settings
        """
        self.config = config
        self.login_bot = LoginAutomation(headless=config.get('headless', False))
        self.extractor = DataExtractor(headless=config.get('headless', False))
        self.data = {}
    
    def run(self) -> Dict[str, Any]:
        """Run complete automation workflow"""
        print("\n" + "="*60)
        print("PORTAL AUTOMATION WORKFLOW")
        print("="*60)
        
        # Step 1: Login
        login_config = self.config.get('login', {})
        success = self.login_bot.login_with_credentials(
            url=login_config['url'],
            username=login_config['username'],
            password=login_config['password'],
            username_selector=login_config['username_selector'],
            password_selector=login_config['password_selector'],
            submit_selector=login_config['submit_selector'],
            success_indicator=login_config.get('success_indicator')
        )
        
        if not success:
            print("\n✗ Login failed - aborting")
            return {}
        
        # Step 2: Navigate to data pages
        extraction_config = self.config.get('extraction', {})
        for page_name, page_config in extraction_config.items():
            print(f"\n{'='*50}")
            print(f"Extracting: {page_name}")
            print(f"{'='*50}")
            
            # Navigate to page
            self.login_bot.navigate_to(page_config['url'])
            
            # Extract data based on type
            if page_config['type'] == 'table':
                self.data[page_name] = self.extractor.extract_table_data(
                    page_config['selector']
                )
            elif page_config['type'] == 'list':
                self.data[page_name] = self.extractor.extract_list_items(
                    page_config['container_selector'],
                    page_config['item_selector']
                )
            elif page_config['type'] == 'custom':
                self.data[page_name] = self.extractor.extract_custom_data(
                    page_config['selectors']
                )
        
        # Step 3: Save data
        self.save_data()
        
        # Step 4: Cleanup
        self.cleanup()
        
        return self.data
    
    def save_data(self):
        """Save extracted data"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"extracted_data_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Data saved to: {filename}")
    
    def cleanup(self):
        """Cleanup resources"""
        self.login_bot.close()
        self.extractor.close()


if __name__ == "__main__":
    print("Browser Automation - Ready to use!")
    print("\nExample usage:")
    print("  bot = LoginAutomation()")
    print("  bot.login_with_credentials(...)")
    print("  extractor = DataExtractor()")
    print("  data = extractor.extract_table_data('table.data')")