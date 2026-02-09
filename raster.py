import argparse
import importlib
from itertools import product
import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt

def main(args):
    xmin, xmax, ymin, ymax = args.window
    width, height = args.resolution
    n_samples = args.samples
    
    # create tensor for image: RGB
    image = np.zeros((height, width, 3))

    # load scene from file args.scene
    scene = importlib.import_module(args.scene).Scene()

    # Inversão para o loop de sub-amostras
    inv_n = 1.0 / n_samples

    # Loop principal por pixel
    for j, i in tqdm(product(range(height), range(width)), total=height*width):
        accumulated_color = np.array([0.0, 0.0, 0.0])
        total_weight = 0.0

        # Sub-amostragem dentro do pixel (Anti-aliasing)
        for sj, si in product(range(n_samples), range(n_samples)):
            
            # Posição relativa da sub-amostra dentro do pixel [0, 1]
            # (si + 0.5) centraliza a amostra dentro da sua sub-célula
            u = (si + 0.5) * inv_n
            v = (sj + 0.5) * inv_n

            # Coordenadas no Universo Matemático
            point = (
                xmin + (xmax - xmin) * (i + u) / width,
                ymin + (ymax - ymin) * (j + v) / height
            )

            # --- Cálculo do Peso pelo Filtro ---
            # d_center é a distância do centro da sub-amostra ao centro do pixel (em escala 0 a 1)
            dx, dy = u - 0.5, v - 0.5
            
            if args.filter == 'box':
                weight = 1.0
            elif args.filter == 'hat':
                # Filtro de tenda: peso cai linearmente conforme se afasta do centro
                weight = max(0, 1 - abs(dx*2)) * max(0, 1 - abs(dy*2))
            elif args.filter == 'gaussian':
                # Gaussiana simplificada (sigma=0.3)
                sigma = 0.3
                weight = np.exp(-(dx**2 + dy**2) / (2 * sigma**2))
            else:
                weight = 1.0

            # --- Teste de Inclusão (in_out) ---
            sample_color = np.array(scene.background.as_list())
            for primitive, color in scene:
                if primitive.in_out(point):
                    sample_color = np.array([color.r, color.g, color.b])
                    break # Primeiro objeto visível (Z-buffer implícito)
            
            accumulated_color += sample_color * weight
            total_weight += weight

        # Atribui a média ponderada ao pixel
        image[j, i] = accumulated_color / total_weight

    # save image as png using matplotlib
    plt.imsave(args.output, image, vmin=0, vmax=1, origin='lower')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Raster module main function")
    parser.add_argument('-s', '--scene', type=str, help='Scene name', default='mickey_scene')
    parser.add_argument('-w', '--window', type=float, nargs=4, help='Window: xmin xmax ymin ymax', default=[0, 8.0, 0, 6.0])
    parser.add_argument('-r', '--resolution', type=int, nargs=2, help='Resolution: width height', default=[800, 600])
    parser.add_argument('-o', '--output', type=str, help='Output file name', default='output.png')
    
    # Novos argumentos para a Parte 3 (Anti-aliasing)
    parser.add_argument('-n', '--samples', type=int, default=1, help='Amostras por eixo (ex: 2 = 2x2=4 amostras)')
    parser.add_argument('-f', '--filter', type=str, choices=['box', 'hat', 'gaussian'], default='box', help='Tipo de filtro')
    
    args = parser.parse_args()
    main(args)