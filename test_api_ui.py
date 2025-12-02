import requests
import allure
from selene import browser, have

API_URL = 'https://demowebshop.tricentis.com'
EMAIL = 'DS1090@mail.ru'
PASSWORD = 'Damir1998'


def test_api_ui():

    with requests.Session() as session:

        with allure.step('register through API'):

            login_headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0",
            "Accept": "text/html,application/xhtml+xml"
        }
        result_login = session.post(
            API_URL + '/login',
            data={'Email': EMAIL, 'Password': PASSWORD, 'RememberMe': False},
            headers=login_headers
        )

        allure.attach(body=result_login.text, name='Login Successful',attachment_type=allure.attachment_type.TEXT,extension='txt')
        allure.attach(body=str(result_login.cookies), name='Cookies', attachment_type=allure.attachment_type.TEXT,extension='txt')

        with allure.step('add item to Cart'):
            add_headers = {
            "User-Agent": "Mozilla/5.0",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        response = session.post(
            API_URL + '/addproducttocart/details/75/1',
            data={
                'product_attribute_75_5_31': '96',
                'product_attribute_75_6_32': '100',
                'product_attribute_75_3_33': '102',
                'addtocart_75.EnteredQuantity': '1'
            },
            headers=add_headers
        )

        with allure.step('check item to Cart'):
            browser.open(API_URL + '/cart')
            browser.driver.add_cookie({'name': 'NOPCOMMERCE.AUTH', 'value': session.cookies.get('NOPCOMMERCE.AUTH')})
            browser.open(API_URL + '/cart')
            browser.element('.product-name').should(have.text('Simple Computer'))
