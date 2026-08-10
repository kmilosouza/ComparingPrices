from pathlib import Path

from PIL import Image

from bs4 import BeautifulSoup
import requests,os

from scripts.readData.readProductsFromPingoDoce import images_dir

#ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = Path(__file__).parent.parent.parent.absolute()

image_dir = os.path.join(ROOT_DIR, "static/images/pingodoce/")
sections_bkp = ["as-nossas-marcas", "promocoes","frutas-e-vegetais", "talho","peixaria","padaria-e-pastelaria",
            "charcutaria-e-queijos", "ovos", "manteiga-margarina-e-natas", "iogurtes-e-sobremesas",
            "leite-e-bebidas-vegetais","take-away", "congelados", "cafe-cha-e-achocolatados",
            "bolachas-cereais-e-guloseimas", "mercearia","aguas-sumos-e-refrigerantes","cervejas-e-sidras"
            , "espirituosas", "vinhos", "limpeza", "casa-e-eletrodomesticos", "livraria-e-papelaria",
            "higiene-pessoal-e-beleza","bebe-e-crianca","parafarmacia","animais","alternativas-alimentares"]

sections = ["as-nossas-marcas"]

for section in sections:
    headers = {}
    url = f"https://www.pingodoce.pt/home/produtos/{section}"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        products = soup.find_all("div", {"class": "product-tile-pd"})
        prod_img_url = soup.find_all("img", {"class": "product-tile-component-image"})
        for item in prod_img_url:
            img = Image.open(requests.get(item['src'], stream=True).raw)
            img_name = item['alt'].replace(" ","")
            img.save(f'{image_dir}{img_name}.png')

        """
        prod_img_url = soup.find_all("a", {"class": "product-tile-image-link"})
        img = Image.open(requests.get(prod_img_url, stream=True).raw)

        img.save('image.jpg')
    
    with open("products.txt", "a", newline="") as txtfile:
        txtfile.write(f"Section {section}\n")
        for item in products:
            txtfile.write(item['data-gtm-info']+"\n")"""
