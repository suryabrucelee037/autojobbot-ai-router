from playwright.sync_api import sync_playwright
import time
import os

def auto_apply(job_url: str, resume_path: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto(job_url)
            page.wait_for_load_state('networkidle')
            
            # Click Easy Apply button
            apply_button = page.locator("button:has-text('Apply'), button:has-text('Easy Apply')").first
            if apply_button.is_visible():
                apply_button.click()
                
                # Fill basic details
                page.fill("input[name*='first']", "Surya")
                page.fill("input[name*='last']", "Maddimsetti")
                page.fill("input[name*='email']", "suryavamsymaddimsetty@gmail.com")
                page.fill("input[name*='phone']", "7981661835")
                
                # Upload Resume
                file_input = page.locator("input[type='file']")
                if file_input.is_visible():
                    file_input.set_input_files(os.path.abspath(resume_path))
                
                # Submit
                page.locator("button:has-text('Submit')").click()
                time.sleep(3) # Wait for confirmation
                return True
        except Exception as e:
            print(f"Failed to apply to {job_url}: {e}")
            return False
        finally:
            browser.close()
    return False