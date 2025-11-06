"""
Run browser automation with example configurations
"""

from automation import PortalAutomation, LoginAutomation, DataExtractor
from example_config import get_config, print_config_template
import json


def run_simple_example():
    """Run a simple automation example"""
    print("\n" + "="*60)
    print("SIMPLE AUTOMATION EXAMPLE")
    print("="*60)
    
    # Create automation instance
    bot = LoginAutomation(headless=False)
    
    try:
        # Example: Login to a website
        print("\nStep 1: Login")
        success = bot.login_with_credentials(
            url='https://example.com/login',
            username='demo_user',
            password='demo_pass',
            username_selector='input[name="username"]',
            password_selector='input[name="password"]',
            submit_selector='button[type="submit"]',
            success_indicator='.dashboard'
        )
        
        if success:
            print("\n✓ Login successful!")
            
            # Example: Extract data
            print("\nStep 2: Extract data")
            extractor = DataExtractor(headless=False)
            
            # Navigate to data page
            bot.navigate_to('https://example.com/data')
            
            # Extract table data
            data = extractor.extract_table_data('table.data-table')
            
            # Save data
            with open('extracted_data.json', 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"\n✓ Extracted {len(data)} records")
            print("✓ Data saved to extracted_data.json")
        
    finally:
        bot.close()


def run_with_config(config_name: str):
    """Run automation with predefined configuration"""
    print("\n" + "="*60)
    print(f"RUNNING AUTOMATION: {config_name.upper()}")
    print("="*60)
    
    # Get configuration
    config = get_config(config_name)
    
    if not config:
        print(f"✗ Configuration '{config_name}' not found")
        return
    
    # Run automation
    automation = PortalAutomation(config)
    data = automation.run()
    
    # Print summary
    print("\n" + "="*60)
    print("EXTRACTION SUMMARY")
    print("="*60)
    
    for key, value in data.items():
        if isinstance(value, list):
            print(f"  {key}: {len(value)} items")
        elif isinstance(value, dict):
            print(f"  {key}: {len(value)} fields")
        else:
            print(f"  {key}: {value}")


def run_custom_extraction():
    """Run custom data extraction"""
    print("\n" + "="*60)
    print("CUSTOM DATA EXTRACTION")
    print("="*60)
    
    bot = LoginAutomation(headless=False)
    
    try:
        # Login
        print("\nLogging in...")
        bot.navigate_to('https://example.com/login')
        
        # Manual login or use credentials
        print("Please complete login manually if needed...")
        input("Press Enter when ready to extract data...")
        
        # Extract custom data
        extractor = DataExtractor(headless=False)
        
        # Define custom selectors
        selectors = {
            'title': 'h1.page-title',
            'description': '.page-description',
            'author': '.author-name',
            'date': '.publish-date',
            'views': '.view-count'
        }
        
        data = extractor.extract_custom_data(selectors)
        
        # Print results
        print("\nExtracted Data:")
        print(json.dumps(data, indent=2))
        
        # Save to file
        with open('custom_data.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        print("\n✓ Data saved to custom_data.json")
        
    finally:
        bot.close()


def interactive_mode():
    """Interactive mode for custom automation"""
    print("\n" + "="*60)
    print("INTERACTIVE AUTOMATION MODE")
    print("="*60)
    
    print("\nThis mode allows you to:")
    print("  1. Navigate to any URL")
    print("  2. Perform login")
    print("  3. Extract data using custom selectors")
    print("  4. Save extracted data")
    
    bot = LoginAutomation(headless=False)
    
    try:
        # Get URL
        url = input("\nEnter URL to navigate to: ").strip()
        bot.navigate_to(url)
        
        # Ask if login is needed
        needs_login = input("\nDoes this page require login? (y/n): ").lower() == 'y'
        
        if needs_login:
            print("\nLogin Configuration:")
            username = input("  Username: ")
            password = input("  Password: ")
            username_selector = input("  Username field selector: ")
            password_selector = input("  Password field selector: ")
            submit_selector = input("  Submit button selector: ")
            
            bot.login_with_credentials(
                url=url,
                username=username,
                password=password,
                username_selector=username_selector,
                password_selector=password_selector,
                submit_selector=submit_selector
            )
        
        # Extract data
        extract_data = input("\nExtract data? (y/n): ").lower() == 'y'
        
        if extract_data:
            extractor = DataExtractor(headless=False)
            
            print("\nData Extraction Options:")
            print("  1. Table data")
            print("  2. List items")
            print("  3. Custom selectors")
            
            choice = input("\nSelect option (1-3): ").strip()
            
            data = None
            
            if choice == '1':
                selector = input("Enter table selector: ")
                data = extractor.extract_table_data(selector)
            
            elif choice == '2':
                container = input("Enter container selector: ")
                item = input("Enter item selector: ")
                data = extractor.extract_list_items(container, item)
            
            elif choice == '3':
                print("\nEnter selectors (format: name=selector, empty to finish):")
                selectors = {}
                while True:
                    entry = input("  ").strip()
                    if not entry:
                        break
                    if '=' in entry:
                        name, selector = entry.split('=', 1)
                        selectors[name.strip()] = selector.strip()
                
                data = extractor.extract_custom_data(selectors)
            
            if data:
                print("\nExtracted Data:")
                print(json.dumps(data, indent=2))
                
                save = input("\nSave data? (y/n): ").lower() == 'y'
                if save:
                    filename = input("Enter filename (default: data.json): ").strip() or 'data.json'
                    with open(filename, 'w') as f:
                        json.dump(data, f, indent=2)
                    print(f"✓ Data saved to {filename}")
        
        input("\nPress Enter to close browser...")
        
    finally:
        bot.close()


def main():
    """Main menu"""
    print("\n" + "="*60)
    print("BROWSER AUTOMATION TOOLKIT")
    print("="*60)
    
    print("\nAvailable Options:")
    print("  1. Run simple example")
    print("  2. Run with predefined config (ecommerce)")
    print("  3. Run with predefined config (banking)")
    print("  4. Run with predefined config (social)")
    print("  5. Run with predefined config (crm)")
    print("  6. Custom extraction")
    print("  7. Interactive mode")
    print("  8. Show configuration template")
    print("  9. Exit")
    
    choice = input("\nSelect option (1-9): ").strip()
    
    if choice == '1':
        run_simple_example()
    elif choice == '2':
        run_with_config('ecommerce')
    elif choice == '3':
        run_with_config('banking')
    elif choice == '4':
        run_with_config('social')
    elif choice == '5':
        run_with_config('crm')
    elif choice == '6':
        run_custom_extraction()
    elif choice == '7':
        interactive_mode()
    elif choice == '8':
        print_config_template()
    elif choice == '9':
        print("\nGoodbye!")
        return
    else:
        print("\n✗ Invalid option")


if __name__ == "__main__":
    main()