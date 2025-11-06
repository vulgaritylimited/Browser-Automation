"""
Example configurations for browser automation
"""

# Example 1: Simple login and data extraction
EXAMPLE_CONFIG_1 = {
    'headless': False,  # Set to True for headless mode
    'login': {
        'url': 'https://example.com/login',
        'username': 'your_username',
        'password': 'your_password',
        'username_selector': 'input[name="username"]',
        'password_selector': 'input[name="password"]',
        'submit_selector': 'button[type="submit"]',
        'success_indicator': '.dashboard'  # Element that appears after successful login
    },
    'extraction': {
        'user_data': {
            'url': 'https://example.com/profile',
            'type': 'custom',
            'selectors': {
                'name': '.profile-name',
                'email': '.profile-email',
                'phone': '.profile-phone',
                'address': '.profile-address'
            }
        },
        'transactions': {
            'url': 'https://example.com/transactions',
            'type': 'table',
            'selector': 'table.transactions'
        }
    }
}

# Example 2: E-commerce portal
ECOMMERCE_CONFIG = {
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
        },
        'account_info': {
            'url': 'https://shop.example.com/account',
            'type': 'custom',
            'selectors': {
                'customer_name': '.account-name',
                'member_since': '.member-date',
                'total_orders': '.order-count',
                'loyalty_points': '.points-balance'
            }
        }
    }
}

# Example 3: Banking portal
BANKING_CONFIG = {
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
        'account_balance': {
            'url': 'https://bank.example.com/accounts',
            'type': 'custom',
            'selectors': {
                'checking_balance': '.checking .balance',
                'savings_balance': '.savings .balance',
                'credit_available': '.credit .available'
            }
        },
        'recent_transactions': {
            'url': 'https://bank.example.com/transactions',
            'type': 'table',
            'selector': 'table.transaction-list'
        }
    }
}

# Example 4: Social media portal
SOCIAL_MEDIA_CONFIG = {
    'headless': False,
    'login': {
        'url': 'https://social.example.com/login',
        'username': 'myusername',
        'password': 'mypassword',
        'username_selector': 'input[type="text"]',
        'password_selector': 'input[type="password"]',
        'submit_selector': 'button[type="submit"]',
        'success_indicator': '.feed-container'
    },
    'extraction': {
        'profile_stats': {
            'url': 'https://social.example.com/profile',
            'type': 'custom',
            'selectors': {
                'followers': '.followers-count',
                'following': '.following-count',
                'posts': '.posts-count',
                'bio': '.profile-bio'
            }
        },
        'notifications': {
            'url': 'https://social.example.com/notifications',
            'type': 'list',
            'container_selector': '.notifications-list',
            'item_selector': '.notification-item'
        }
    }
}

# Example 5: CRM portal
CRM_CONFIG = {
    'headless': False,
    'login': {
        'url': 'https://crm.example.com/login',
        'username': 'sales@company.com',
        'password': 'crmpass123',
        'username_selector': '#username',
        'password_selector': '#password',
        'submit_selector': '.login-button',
        'success_indicator': '.dashboard-header'
    },
    'extraction': {
        'leads': {
            'url': 'https://crm.example.com/leads',
            'type': 'table',
            'selector': 'table.leads-table'
        },
        'opportunities': {
            'url': 'https://crm.example.com/opportunities',
            'type': 'table',
            'selector': 'table.opportunities-table'
        },
        'dashboard_metrics': {
            'url': 'https://crm.example.com/dashboard',
            'type': 'custom',
            'selectors': {
                'total_leads': '.metric-leads',
                'conversion_rate': '.metric-conversion',
                'revenue': '.metric-revenue',
                'active_deals': '.metric-deals'
            }
        }
    }
}


def get_config(config_name: str):
    """Get configuration by name"""
    configs = {
        'example': EXAMPLE_CONFIG_1,
        'ecommerce': ECOMMERCE_CONFIG,
        'banking': BANKING_CONFIG,
        'social': SOCIAL_MEDIA_CONFIG,
        'crm': CRM_CONFIG
    }
    return configs.get(config_name)


def print_config_template():
    """Print configuration template"""
    template = """
# Configuration Template
config = {
    'headless': False,  # Run browser in headless mode
    'login': {
        'url': 'LOGIN_PAGE_URL',
        'username': 'YOUR_USERNAME',
        'password': 'YOUR_PASSWORD',
        'username_selector': 'CSS_SELECTOR_FOR_USERNAME_FIELD',
        'password_selector': 'CSS_SELECTOR_FOR_PASSWORD_FIELD',
        'submit_selector': 'CSS_SELECTOR_FOR_SUBMIT_BUTTON',
        'success_indicator': 'CSS_SELECTOR_THAT_APPEARS_AFTER_LOGIN'
    },
    'extraction': {
        'data_name': {
            'url': 'PAGE_URL',
            'type': 'table',  # or 'list', 'custom'
            'selector': 'CSS_SELECTOR_FOR_TABLE'
        }
    }
}
"""
    print(template)


if __name__ == "__main__":
    print("Available configurations:")
    print("  - example: Simple login and data extraction")
    print("  - ecommerce: E-commerce portal")
    print("  - banking: Banking portal")
    print("  - social: Social media portal")
    print("  - crm: CRM portal")
    print("\nUse get_config('name') to retrieve a configuration")
    print("\nConfiguration Template:")
    print_config_template()