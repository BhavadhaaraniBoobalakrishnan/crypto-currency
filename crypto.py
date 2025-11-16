from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://coinmarketcap.com/")
driver.maximize_window()
wait = WebDriverWait(driver, 15)
rows = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//table/tbody/tr")))
coin_data = []

for i, row in enumerate(rows[:10], start=1):  # Top 10 coins
    try:
        cells = row.find_elements(By.TAG_NAME, "td")
        
        # Name and Symbol in 2nd column
        name = cells[2].find_element(By.TAG_NAME, "p").text
        symbol = cells[2].find_elements(By.TAG_NAME, "p")[1].text
        
        # Price, 24h Change, Market Cap as strings
        price = cells[3].text
        change_24h = cells[4].text
        market_cap = cells[7].text

        coin_data.append({
            "Rank": i,
            "Name": name,
            "Symbol": symbol,
            "Price": price,
            "24h Change": change_24h,
            "Market Cap": market_cap
        })
    except Exception as e:
        print(f"Skipped row {i}: {e}")
df = pd.DataFrame(coin_data)
print(df.to_string(index=False))
df.to_csv("crypto_data.csv", index=False)
print("\n✅ Data saved to crypto_data.csv")

driver.quit()