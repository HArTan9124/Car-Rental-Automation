import os
import time
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
)
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
WAIT_TIME = 25
DOWNLOAD_DIR = os.path.join(os.getcwd(), "downloads")


# ---------- Browser Setup ----------
def setup_browser():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Configure Chrome for auto-download
    prefs = {
        "download.default_directory": DOWNLOAD_DIR,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True,
    }
    options.add_experimental_option("prefs", prefs)

    # options.add_argument("--headless=new")  # Uncomment for headless CI

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.wait = WebDriverWait(driver, WAIT_TIME)
    return driver


# ---------- Utility: Safe Click ----------
def safe_click(driver, locator, retries=3):
    # Try repeatedly using the standard clickable wait first
    for attempt in range(retries):
        try:
            el = driver.wait.until(EC.element_to_be_clickable(locator))
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
            time.sleep(0.2)
            driver.execute_script("arguments[0].click();", el)
            return
        except (StaleElementReferenceException, ElementClickInterceptedException, TimeoutException) as e:
            print(f"⚠️ Click failed (attempt {attempt+1}): {type(e).__name__}")
            time.sleep(0.6)

    # Fallback strategies if standard click fails:
    # 1) Try clicking any matching elements found
    try:
        els = driver.find_elements(*locator)
        for el in els:
            try:
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                time.sleep(0.1)
                driver.execute_script("arguments[0].click();", el)
                return
            except Exception:
                continue
    except Exception:
        pass

    # 2) If locator is a CSS selector, try document.querySelector as a last resort
    try:
        if locator[0] == By.CSS_SELECTOR:
            js = (
                "const sel = document.querySelector('" + locator[1].replace("'", "\\'") + "');"
                "if(sel){ sel.scrollIntoView({block:'center'}); sel.click(); true } else false"
            )
            res = driver.execute_script(js)
            if res:
                return
    except Exception:
        pass

    # 3) If locator is an XPath, try document.evaluate to get the first matching node and click it
    try:
        if locator[0] == By.XPATH:
            xp = locator[1].replace("\\\"", "\\\\\"")
            js = (
                "const node = document.evaluate(\"" + xp + "\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;"
                "if(node){ node.scrollIntoView({block:'center'}); node.click(); true } else false"
            )
            res2 = driver.execute_script(js)
            if res2:
                return
    except Exception:
        pass

    raise RuntimeError(f"❌ Unable to click: {locator}")


# ---------- Robust Date Setter ----------
def react_set_date_resilient(driver, label_text, dt):
    iso_date = dt.strftime("%Y-%m-%d")
    print(f"📅 Setting '{label_text}' → {iso_date}")

    locator = (By.XPATH, f"//label[contains(.,'{label_text}')]/following::input[1]")

    for attempt in range(3):
        try:
            input_el = driver.wait.until(EC.presence_of_element_located(locator))
            driver.execute_script("""
                const el = arguments[0];
                const val = arguments[1];
                const nativeSetter = Object.getOwnPropertyDescriptor(
                    window.HTMLInputElement.prototype, 'value'
                ).set;
                nativeSetter.call(el, val);
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
            """, input_el, iso_date)
            time.sleep(0.6)
            input_el = driver.wait.until(EC.presence_of_element_located(locator))
            cur_val = driver.execute_script("return arguments[0].value;", input_el)
            print(f"✅ '{label_text}' now = {cur_val}")
            if cur_val and cur_val.startswith(iso_date):
                return True
        except StaleElementReferenceException:
            print(f"⚠️ Stale element for '{label_text}', retrying... ({attempt+1})")
            time.sleep(0.6)
        except Exception as e:
            print(f"⚠️ Error while setting '{label_text}' ({type(e).__name__}), retrying...")
            time.sleep(0.6)
    print(f"❌ Could not set '{label_text}' even after retries.")
    return False


# ---------- Wait for File Download ----------
def wait_for_download(expected_ext=".pdf", timeout=15):
    print("⏳ Waiting for receipt download...")
    for _ in range(timeout * 2):
        for file in os.listdir(DOWNLOAD_DIR):
            if file.lower().endswith(expected_ext):
                print(f"📄 Downloaded file found: {file}")
                return True
        time.sleep(0.5)
    print("⚠️ No file downloaded within timeout.")
    return False


# ---------- Main Test Flow ----------
def test_booking_flow():
    driver = setup_browser()
    print("🌐 Navigating to:", BASE_URL)
    try:
        driver.get(BASE_URL)
        print("✅ Page loaded successfully")
    except Exception as e:
        print(f"❌ Failed to load page: {e}")
        driver.quit()
        raise

    try:
        # Step 1: Go to Catalog
        safe_click(driver, (By.CSS_SELECTOR, "a[href='/catalog']"))
        print("✅ Navigated to catalog")

        # Step 2: Click first car card
        driver.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a[href*='/catalog/']")))
        safe_click(driver, (By.XPATH, "(//a[contains(@href, '/catalog/')])[1]"))
        print("✅ Opened first car details")
        
        # Wait for car details to load (with retry logic for API fetch)
        time.sleep(2)
        
        # Check for errors in console
        try:
            logs = driver.get_log('browser')
            for log in logs:
                if 'error' in log['level'].lower():
                    print(f"⚠️ Browser console error: {log['message']}")
        except:
            pass

        # Step 3: Wait for booking panel
        driver.wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(.,'Pickup Date')]")))
        print("✅ Booking form visible")

        # Step 4: Fill Dates (date only)
        pickup_dt = datetime.now() + timedelta(days=1)
        dropoff_dt = pickup_dt + timedelta(days=5)
        ok1 = react_set_date_resilient(driver, "Pickup Date", pickup_dt)
        ok2 = react_set_date_resilient(driver, "Return Date", dropoff_dt)
        if not (ok1 and ok2):
            raise AssertionError("❌ Failed to fill pickup or dropoff date fields")

        # Step 5: Click "Done"
        safe_click(driver, (By.XPATH, "//button[contains(.,'Done')]"))
        print("✅ Clicked Done")

        # Step 6: Click "Book Now"
        time.sleep(0.8)
        safe_click(driver, (By.XPATH, "//button[contains(.,'Book Now')]"))
        print("✅ Clicked Book Now")

        # Step 7: Wait for checkout page
        driver.wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(.,'Confirm') and contains(.,'Pay')]"))
        )
        print("💳 Checkout page loaded successfully.")

        # Step 8: Click Confirm & Pay
        safe_click(driver, (By.XPATH, "//button[contains(.,'Confirm') and contains(.,'Pay')]"))
        print("✅ Clicked Confirm & Pay")

        # Step 9: Verify Booking Confirmation
        time.sleep(2)
        body_text = driver.find_element(By.TAG_NAME, "body").text.lower()
        url = driver.current_url.lower()
        if any(k in body_text for k in ["confirmation", "thank", "receipt", "booking"]) or "/confirmation" in url:
            print("🎉 Booking confirmed.")
        else:
            raise AssertionError(f"❌ Booking not confirmed. Page snippet: {body_text[:150]}")

        # Step 10: Click "Download Receipt"
        driver.wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(.,'Download Receipt')]")))
        safe_click(driver, (By.XPATH, "//button[contains(.,'Download Receipt')]"))
        print("✅ Clicked Download Receipt")

        # Step 11: Verify PDF Download
        downloaded = wait_for_download(".pdf", timeout=20)
        if not downloaded:
            raise AssertionError("❌ Receipt PDF was not downloaded.")
        else:
            print("🎯 Receipt download verified successfully!")

    finally:
        driver.quit()
        print("🧹 Browser closed successfully.")
