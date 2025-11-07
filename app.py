import io 
from PIL import Image 
from backgroundremover.bg import remove

image_path = "./jaguar.png"

# Leitura do arquivo em bytes
with open(image_path, "rb") as f:
    img_data = f.read()

img_without_back = remove(img_data)

try:
    image_final = Image.open(io.BytesIO(img_without_back))

except Exception as e:
    print(f"Erro ao carregar a imagem como bytes: {e}. Verificando se é um array.")
    raise 

image_final.save('img_without_back.png') 

print("✅ Remoção de fundo concluída e imagem salva como 'img_without_back.png'!")