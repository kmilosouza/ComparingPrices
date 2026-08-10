import os, json
from pathlib import Path
ROOT_DIR = Path(__file__).parent.parent.parent.absolute()

products_pingo_doce = os.path.join(ROOT_DIR, "resources/products/products-modified.txt")
images_dir = "images/pingodoce/"

class TransformPingoDoce:
    def __init__(self):
        self.products = self.transform_pingo_doce()

    def transform_pingo_doce(self):
        products = []
        with open(products_pingo_doce, "r") as pingo_doce:
            for linha in pingo_doce:
                product = {}
                if "Section" in linha:
                    continue
                else:
                    content = json.loads(linha.strip())
                product["currency"] = content["currency"]
                product["value"] = content["value"]
                product["item_name"] = content["items"][0]["item_name"]
                product["img"] = images_dir+ content["items"][0]["item_name"].replace(" ","")+".png"
                products.append(product)
        return products

t = TransformPingoDoce()
print(t.products)