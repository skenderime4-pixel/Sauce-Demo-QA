from playwright.sync_api import Page, expect
from helpers import login_function

def test_price_low_to_high(page: Page):
	page.goto("https://www.saucedemo.com/")

	#Login
	login_function(page, "standard_user", "secret_sauce")

	#Choosing the option from the dropdown menu
	page.locator(".product_sort_container").select_option("lohi")

	#Collecting the prices
	prices=page.locator(".inventory_item_price").all_text_contents()

	numeric_prices=[]

	for price in prices:
		number=float(price.replace("$", ""))
		numeric_prices.append(number)

	sorted_prices= sorted(numeric_prices)

	assert len(numeric_prices) > 0
	assert numeric_prices == sorted_prices

def test_price_high_to_low(page: Page):
	page.goto("https://www.saucedemo.com/")

	#Login
	login_function(page, "standard_user", "secret_sauce")

	page.locator(".product_sort_container").select_option("hilo")
	prices=page.locator(".inventory_item_price").all_text_contents()

	numeric_prices=[]

	for price in prices:
		number=float(price.replace("$", ""))
		numeric_prices.append(number)

	sorted_prices=sorted(numeric_prices, reverse=True)

	assert len(numeric_prices)>0
	assert numeric_prices==sorted_prices
