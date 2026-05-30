import pandas as pd
from os.path import exists
import product

class Collector:
    def __init__(self,filename):
        if exists(filename):
            raw = pd.read_excel(filename)
            self.data = raw[raw["Причина статуса"] == "Нет предложений"].sort_values(by='Город')
            self.results = pd.DataFrame(columns=["Производитель","Название товара","Статус"])
        else:
            raise FileNotFoundError

    def add(self, other:product):
        self.results.loc[len(self.results)] = {"Производитель": other.brand,
                                               "Название товара": other.title,
                                               "Статус": other.status
                                               }

    # def add_if_correct(self, url:str):
    #     match = re.fullmatch(r"^https?:\/\/(?:www\.)?parterra\.ru\/product\/(.+)-(.+)-(.+)\/", url)
    #     if match:
    #         status= match.group(1)
    #         product = match.group(3)
    #         brand = match.group(2)
    #         if self.is_brand_correct(brand):
    #             self.results.loc[len(self.results)] ={"Производитель":brand,
    #                                               "Название товара":product,
    #                                               "Статус":status
    #             }
    #             return True
    #         else:
    #             print(f"{url} ignored. Brand is not correct")
    #             return False
    #     else:
    #         print(f"{url} did not match")
    #         return False

    def write_result(self, path:str):
        if self.results.shape[0] > 0:
            self.results.to_excel(path, sheet_name='Sheet1', index=False)
        else:
            print("results not found")


# if __name__ == "__main__":
    # df = pd.read_excel(r"C:\Users\PrimaryUser\PycharmProjects\ParterraParser\data\raw.xlsx")
    # collector = Collector(config.path_to_source_file, config.brands)
    # collector.add_if_correct("https://parterra.ru/product/nsin0011840593-vag-07z121011/")
    # print(collector.results)
    # collector.write_result(config.path_to_result_file)