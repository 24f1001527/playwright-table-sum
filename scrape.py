from playwright.sync_api import sync_playwright

urls = [
"https://sanand0.github.io/tdsdata/js_table/?seed=30",
"https://sanand0.github.io/tdsdata/js_table/?seed=31",
"https://sanand0.github.io/tdsdata/js_table/?seed=32",
"https://sanand0.github.io/tdsdata/js_table/?seed=33",
"https://sanand0.github.io/tdsdata/js_table/?seed=34",
"https://sanand0.github.io/tdsdata/js_table/?seed=35",
"https://sanand0.github.io/tdsdata/js_table/?seed=36",
"https://sanand0.github.io/tdsdata/js_table/?seed=37",
"https://sanand0.github.io/tdsdata/js_table/?seed=38",
"https://sanand0.github.io/tdsdata/js_table/?seed=39"
]

total_sum = 0

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    for url in urls:
        page.goto(url)

        cells = page.locator("td").all_text_contents()

        for value in cells:
            try:
                total_sum += int(value)
            except:
                pass

    browser.close()

print("TOTAL =", total_sum)
