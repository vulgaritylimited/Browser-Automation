# Browser Automation

Selenium-based automation for authenticated portal login and data extraction.

## Features

- 🔐 **Automated Login**: Handle username/password authentication
- 💾 **Session Persistence**: Save and restore login sessions
- 📊 **Data Extraction**: Tables, lists, and custom selectors
- 📄 **Pagination Support**: Extract data across multiple pages
- 📸 **Screenshot Capture**: Save page screenshots for debugging
- 👻 **Headless Mode**: Run without visible browser window
- ⚙️ **Configuration-Based**: Easy setup with JSON configs

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Basic Login Example

```python
from automation import LoginAutomation

# Create bot
bot = LoginAutomation(headless=False)

# Login
success = bot.login_with_credentials(
    url='https://example.com/login',
    username='your_username',
    password='your_password',
    username_selector='input[name="username"]',
    password_selector='input[name="password"]',
    submit_selector='button[type="submit"]',
    success_indicator='.dashboard'
)

if success:
    print("Login successful!")
    # Session is automatically saved

bot.close()
```

### 3. Extract Data

```python
from automation import DataExtractor

extractor = DataExtractor(headless=False)

# Navigate to page
extractor.navigate_to('https://example.com/data')

# Extract table
data = extractor.extract_table_data('table.data-table')

# Save data
import json
with open('data.json', 'w') as f:
    json.dump(data, f, indent=2)

extractor.close()
```

## Core Classes

### LoginAutomation

Handle authentication and login flows:

```python
from automation import LoginAutomation

bot = LoginAutomation(headless=False, timeout=10)

# Login with credentials
bot.login_with_credentials(
    url='https://portal.com/login',
    username='user@example.com',
    password='password123',
    username_selector='#email',
    password_selector='#password',
    submit_selector='button.login-btn',
    success_indicator='.dashboard'
)

# Session is saved automatically
# Next time, session will be restored
```

### DataExtractor

Extract data from authenticated pages:

```python
from automation import DataExtractor

extractor = DataExtractor(headless=False)

# Extract table data
table_data = extractor.extract_table_data('table.transactions')

# Extract list items
list_data = extractor.extract_list_items('.list-container', '.list-item')

# Extract custom data
custom_data = extractor.extract_custom_data({
    'title': 'h1.page-title',
    'author': '.author-name',
    'date': '.publish-date',
    'views': '.view-count'
})

# Extract paginated data
all_data = extractor.extract_paginated_data(
    data_selector='.item',
    next_button_selector='.next-page',
    max_pages=10
)
```

### PortalAutomation

Complete workflow automation:

```python
from automation import PortalAutomation

config = {
    'headless': False,
    'login': {
        'url': 'https://portal.com/login',
        'username': 'user@example.com',
        'password': 'password123',
        'username_selector': '#email',
        'password_selector': '#password',
        'submit_selector': 'button.login',
        'success_indicator': '.dashboard'
    },
    'extraction': {
        'profile': {
            'url': 'https://portal.com/profile',
            'type': 'custom',
            'selectors': {
                'name': '.profile-name',
                'email': '.profile-email'
            }
        },
        'transactions': {
            'url': 'https://portal.com/transactions',
            'type': 'table',
            'selector': 'table.transactions'
        }
    }
}

automation = PortalAutomation(config)
data = automation.run()
# Data is automatically saved to JSON file
```

## Configuration Examples

### E-commerce Portal

```python
config = {
    'headless': False,
    'login': {
        'url': 'https://shop.example.com/login',
        'username': 'customer@email.com',
        'password': 'password123',
        'username_selector': '#email',
        'password_selector': '#password',
        'submit_selector': 'button.login-btn',
        'success_indicator': '.account-menu'
    },
    'extraction': {
        'orders': {
            'url': 'https://shop.example.com/orders',
            'type': 'table',
            'selector': 'table.order-history'
        },
        'wishlist': {
            'url': 'https://shop.example.com/wishlist',
            'type': 'list',
            'container_selector': '.wishlist-container',
            'item_selector': '.wishlist-item'
        }
    }
}
```

### Banking Portal

```python
config = {
    'headless': False,
    'login': {
        'url': 'https://bank.example.com/login',
        'username': 'user123',
        'password': 'securepass',
        'username_selector': 'input[name="userId"]',
        'password_selector': 'input[name="password"]',
        'submit_selector': 'button#loginBtn',
        'success_indicator': '.account-summary'
    },
    'extraction': {
        'balance': {
            'url': 'https://bank.example.com/accounts',
            'type': 'custom',
            'selectors': {
                'checking': '.checking .balance',
                'savings': '.savings .balance'
            }
        },
        'transactions': {
            'url': 'https://bank.example.com/transactions',
            'type': 'table',
            'selector': 'table.transaction-list'
        }
    }
}
```

## Interactive Mode

Run the interactive automation tool:

```bash
python run_automation.py
```

Select option 7 for interactive mode, which allows you to:
1. Navigate to any URL
2. Perform login interactively
3. Extract data using custom selectors
4. Save extracted data

## Advanced Features

### Session Management

```python
# Save session
bot.save_session()

# Load session
if bot.load_session():
    print("Session restored")
    bot.driver.refresh()
```

### Screenshots

```python
# Take screenshot
bot.take_screenshot('page.png')
```

### Scrolling

```python
# Scroll to element
bot.scroll_to_element(By.CSS_SELECTOR, '.footer')

# Scroll to bottom
bot.scroll_to_bottom()
```

### Wait for Elements

```python
# Wait for element to appear
if bot.wait_for_element(By.CSS_SELECTOR, '.loading', timeout=10):
    print("Element appeared")

# Wait for URL change
if bot.wait_for_url_change(current_url, timeout=10):
    print("URL changed")
```

### Custom Element Interactions

```python
# Click element
bot.click_element(By.CSS_SELECTOR, 'button.submit')

# Input text
bot.input_text(By.CSS_SELECTOR, 'input[name="search"]', 'query')

# Get text
text = bot.get_text(By.CSS_SELECTOR, '.result')

# Get attribute
href = bot.get_attribute(By.CSS_SELECTOR, 'a.link', 'href')
```

## Selector Types

The automation supports multiple selector types:

```python
from selenium.webdriver.common.by import By

# CSS Selector (recommended)
By.CSS_SELECTOR, '.class-name'
By.CSS_SELECTOR, '#id-name'
By.CSS_SELECTOR, 'input[name="username"]'

# XPath
By.XPATH, '//div[@class="content"]'

# ID
By.ID, 'element-id'

# Name
By.NAME, 'element-name'

# Class Name
By.CLASS_NAME, 'class-name'

# Tag Name
By.TAG_NAME, 'div'
```

## Best Practices

1. **Use CSS Selectors**: More readable and maintainable than XPath
2. **Implement Waits**: Always wait for elements to load
3. **Save Sessions**: Avoid repeated logins
4. **Handle Errors**: Implement try-catch blocks
5. **Take Screenshots**: Useful for debugging
6. **Use Headless Mode**: In production for better performance
7. **Clean Up**: Always close the browser

## Error Handling

```python
from automation import LoginAutomation
from selenium.common.exceptions import TimeoutException

bot = LoginAutomation()

try:
    success = bot.login_with_credentials(...)
    if success:
        # Extract data
        data = bot.extract_table_data('table')
    else:
        print("Login failed")
except TimeoutException:
    print("Element not found - timeout")
    bot.take_screenshot('error.png')
except Exception as e:
    print(f"Error: {e}")
finally:
    bot.close()
```

## Troubleshooting

**Chrome driver not found**
```bash
# Install webdriver-manager
pip install webdriver-manager

# It will automatically download the correct driver
```

**Login fails**
- Verify selectors are correct (use browser DevTools)
- Check if CAPTCHA is present
- Increase timeout values
- Try non-headless mode for debugging
- Take screenshots to see what's happening

**Elements not found**
- Wait for page to load completely
- Use explicit waits
- Check if element is in an iframe
- Verify selector syntax
- Print page source for debugging

**Session not persisting**
- Check if cookies are being saved
- Verify session file permissions
- Some sites may invalidate sessions quickly

## Examples

See `example_config.py` for pre-configured examples:
- E-commerce portal
- Banking portal
- Social media portal
- CRM portal

Run examples:
```bash
python run_automation.py
```

## File Structure

```
browser-automation/
├── automation.py          # Core automation classes
├── example_config.py      # Example configurations
├── run_automation.py      # Interactive runner
├── requirements.txt       # Dependencies
└── README.md             # This file
```

## Production Deployment

### Using Headless Mode

```python
bot = LoginAutomation(headless=True)
```

### Docker Deployment

```dockerfile
FROM python:3.11-slim

# Install Chrome
RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "run_automation.py"]
```

## License

MIT License - Free for commercial and personal use.