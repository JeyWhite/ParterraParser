import re


class Product:
    def __init__(self, props: str, link: str ):
        prop_list: list = props.split("\n")
        self.__title: str = prop_list[0]
        self.__link: str = link
        self.__brand: str = self.__get_brand(prop_list[1])
        self.__status: str = self.__split_link(self.__link)
        if len(prop_list) >=3:
            self.__original: bool = True if prop_list[2] == "Оригинал" else False
        else:
            self.__original: bool = False

    @property
    def title(self) -> str:
        return self.__title

    @property
    def brand(self) -> str:
        return self.__brand

    @property
    def status(self) -> str:
        return str(self.__status)

    @staticmethod
    def __get_brand(raw_str):
        return raw_str.split(' ')[0]

    @staticmethod
    def __split_link(link):
        match = re.fullmatch(r"^https?:\/\/(?:www\.)?parterra\.ru\/product\/(.+)-(.+)-(.+)\/", link)
        if match:
            return match.group(1)
        else:
            return None

    @property
    def is_original(self):
        return self.__original

    def is_brand_correct(self, brands: list[str]):
        return self.brand.upper() in brands

    # str.split(props,"\n")
    def __str__(self):
        return f"title: {self.title}\tbrand: {self.brand}\tstatus: {self.status}\tis_original:{self.is_original}\tlink: {self.__link}"


# if __name__ == "__main__":
#     product = Product('Lada 21080-2905402-02', 'Амортизатор\tLada 21080-2905402-02\nОригинал',
#                       'https://parterra.ru/product/nsii0024383926-lada-21080290540202/')
#     print(product.__str__())
#     # product = Product('СААЗ 21080-2905402-02', 'Амортизатор\nСААЗ 21080-2905402-02',
#     #                   'https://parterra.ru/product/nsii0024383947-saaz-21080290540202/')
