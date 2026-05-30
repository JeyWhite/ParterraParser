import config
from collector import Collector
from parser import Parser
import time

def main():
    collector = Collector(config.path_to_source_file)
    brands = list(map(lambda elem: str.upper(elem), config.brands))
    with Parser(timeout=config.timeout) as parser:
        try:
            for i in range(collector.data.shape[0]):
                city = str.strip(str(collector.data['Город'].iloc[i]))
                title = str.strip(str(collector.data['Решение'].iloc[i]))
                product = parser.parse(city, title)
                if product is not None:
                    print(product)
                    if not product.is_original:
                        print("is not original!")
                        continue
                    if not product.is_brand_correct(brands):
                        print("is not correct brand!")
                        continue
                    collector.add(product)
                else:
                    print(f"Item {title} not found in {city}")
        except Exception as e:
            print("parsing error")
            raise e
        finally:
            collector.write_result(config.path_to_result_file)

if __name__ == '__main__':
    begin = time.time()
    main()
    end = time.time() - begin
    print(f"Total time: {end}")