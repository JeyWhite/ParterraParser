import urllib.parse
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from product import Product




class Parser:
    def __init__(self, timeout):
        options = webdriver.ChromeOptions()
        options.page_load_strategy = "eager" # не ждем пока страница прогрузится(это капец как долго)
        self.__driver = webdriver.Chrome(options)
        self.__driver.set_page_load_timeout(timeout)
        self.__driver.maximize_window()
        self.url = "https://parterra.ru/"
        self.timeout = timeout

    def load_page(self, city:str = None):
        link = self.get_city_link(city) if city is not None else self.url
        # if city is not None:
        #     link = self.get_city_link(city)
        # else:
        #     link = self.url
        try:
            self.__driver.get(link)
        except TimeoutException:
            print("Loading took too long")


    def get_city_link(self, city):
        endpoint = "utils/"
        params = {
            "action": "set_user_location",
            "city": city,
            "redirect": "y",
        }
        return self.url+endpoint+"?"+urllib.parse.urlencode(params)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.__driver.quit()

    def is_city_correct(self, city) -> bool:
        if self.__driver.session_id is None:
            return False
        elif not self.__driver.current_url.startswith(self.url):
            return False
        else:
            try:
                current_city = WebDriverWait(self.__driver, self.timeout).until(
                    ec.presence_of_element_located(
                        (By.XPATH, f'//*[@id="citySelect"]/span[@data-role="city.current"]'))).text
                if str.upper(city) == str.upper(current_city):
                    return True
                else:
                    return False
            except(NoSuchElementException, TimeoutException):
                return False

    def search_item(self, title):
        endpoint = "search/"
        params = {
            "text": title,
        }
        self.__driver.get(self.url + endpoint + "?" + urllib.parse.urlencode(params))

    def is_items_found(self)->bool:
        try:
            answer = WebDriverWait(self.__driver, self.timeout).until(
                ec.any_of(
                    ec.presence_of_element_located((By.XPATH,
                                                   '//div[@class="catalog-page"]/div[@class="catalog-header"]/h1[@class="h1"]')),
                    ec.presence_of_element_located((By.XPATH,
                                                   '//div[@class="goods-items" and @data-role="product.container"]'))
                )
            )
            if answer.text.startswith("Ничего не нашлось по запросу"):
                return False
            items = self.__driver.find_elements(By.XPATH,
                '//div[@class="goods-items" and @data-role="product.container"]/div[@class="goods-item" and @data-role="catalog.goods.item"]')
            if len(items) != 0:
                return True
            else:
                return False
        except (NoSuchElementException,TimeoutException):
            return False

    def extract_item(self):
        path = """//div[@class="goods-items" and @data-role="product.container"]
        /div[@class="goods-item" and @data-role="catalog.goods.item"]
        /div[@class="left"]
        /a
        """
        try:
            items = self.__driver.find_elements(By.XPATH, path)
            element = items[0]
            # prod = Product(element.get_attribute("href"),)
            link = element.get_attribute("href")
            #name = element.get_attribute("title")
            #original = element.find_element(By.XPATH,'//div[@class="name-badge-catalog"]').text #original
            props = element.find_element(By.XPATH, '//a[@class="name"]').text  # props
            #title = element.find_element(By.XPATH, '//a[@class="name"]/div[@class="props"]/span').text #props
            return Product(props, link)

        except (NoSuchElementException,TimeoutException):
            return None

    def parse(self, city,title):
        if not self.is_city_correct(city):
            self.load_page(city)
        self.search_item(title)
        if self.is_items_found():
            return self.extract_item()
        else:
            return None


# if __name__ == "__main__":
#     with Parser(timeout=60) as parser:
#         res = parser.parse("Москва","21080-2905402-02")
#         print("результатик:")
#         print(res)