import numpy as np
import matplotlib.pyplot as plt

# 1. Definimos uma 'seed' (semente) para garantir que os números aleatórios 
# sejam sempre os mesmos da imagem que você enviou.
np.random.seed(42) 

# 2. Criamos uma matriz 10x10 com valores entre 0 e 255
# (O tamanho 10x10 cria esses quadrados grandes e visíveis)
band = np.random.randint(0, 256, size=(10, 10))

# 3. Configuração do gráfico para ficar idêntico ao print
plt.figure(figsize=(6, 5))
plt.imshow(band, cmap="gray", interpolation='nearest') # 'nearest' mantém os quadrados nítidos
plt.title("Demo Raster")
plt.colorbar()

# Removemos as etiquetas dos eixos se quiser um visual ainda mais limpo, 
# mas mantive conforme a imagem enviada.
plt.show()