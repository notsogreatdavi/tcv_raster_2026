import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from collections import deque
import argparse

# --- Aritmética Intervalar Simplificada ---
def interval_sqr(iv):
    """Eleva um intervalo [min, max] ao quadrado."""
    a, b = iv
    if a >= 0:
        return (a*a, b*b)
    elif b <= 0:
        return (b*b, a*a)
    else:
        # Cruza o zero
        return (0, max(a*a, b*b))

def interval_add(iv1, iv2):
    """Soma dois intervalos."""
    return (iv1[0] + iv2[0], iv1[1] + iv2[1])

def interval_mul(iv1, iv2):
    """Multiplica dois intervalos (usado para 2*x*y)."""
    # Maneira ingênua mas funcional para este caso
    products = [iv1[0]*iv2[0], iv1[0]*iv2[1], iv1[1]*iv2[0], iv1[1]*iv2[1]]
    return (min(products), max(products))

def interval_mag_sqr(iv_real, iv_imag):
    """Magnitude ao quadrado mínima e máxima do intervalo complexo."""
    # Para garantir escape, olhamos o menor valor possível da magnitude
    # Se min_mag > 4, TODOS os pontos no retângulo escaparam.
    
    # Quadrados dos intervalos
    sq_r = interval_sqr(iv_real)
    sq_i = interval_sqr(iv_imag)
    
    # Soma dos quadrados (magnitude^2)
    # O intervalo resultante é [min_mag^2, max_mag^2]
    return interval_add(sq_r, sq_i)

# --- Lógica do Mandelbrot Intervalar ---
def check_rect(c_real_iv, c_imag_iv, max_iter=50):
    """
    Retorna:
    0: WHITE (Garantido fora/escape)
    1: BLACK (Provavelmente dentro - heurística)
    2: GRAY (Indeciso/Fronteira)
    """
    
    # Z inicial é 0 (intervalo [0,0])
    z_r = (0.0, 0.0)
    z_i = (0.0, 0.0)
    
    for _ in range(max_iter):
        # Z^2 = (x^2 - y^2) + i(2xy)
        zr2 = interval_sqr(z_r)
        zi2 = interval_sqr(z_i)
        
        # Parte Real: xr^2 - yi^2 + cr
        # Subtração de intervalo [a,b] - [c,d] = [a-d, b-c]
        sub = (zr2[0] - zi2[1], zr2[1] - zi2[0])
        z_r_new = interval_add(sub, c_real_iv)
        
        # Parte Imaginária: 2xy + ci
        two_xy = interval_mul(z_r, z_i)
        two_xy = (two_xy[0] * 2, two_xy[1] * 2)
        z_i_new = interval_add(two_xy, c_imag_iv)
        
        z_r = z_r_new
        z_i = z_i_new
        
        # Verifica magnitude
        mag = interval_mag_sqr(z_r, z_i)
        
        # Se o MENOR valor possível da magnitude for > 4,
        # ENTÃO todos os pontos nesse quadrado escaparam com certeza.
        if mag[0] > 4.0:
            return 0 # WHITE / OUTSIDE
            
    # Se chegamos aqui, o quadrado pode estar totalmente dentro OU misto.
    # Esta é uma simplificação. O método rigoroso usaria grafos.
    # Aqui, se o intervalo cresceu demais sem escapar, assumimos GRAY.
    # Se manteve-se pequeno, assumimos BLACK.
    return 2 # GRAY / UNCERTAIN

def main():
    parser = argparse.ArgumentParser(description="Rasterização Intervalar (Quadtree)")
    parser.add_argument('-o', '--output', default='mandelbrot_trust.png')
    parser.add_argument('-d', '--depth', type=int, default=8, help='Profundidade máxima da Quadtree')
    args = parser.parse_args()

    # Configuração da Janela
    xmin, xmax = -2.0, 1.0
    ymin, ymax = -1.5, 1.5
    
    # Fila para Quadtree: (x_min, x_max, y_min, y_max, depth)
    queue = deque([(xmin, xmax, ymin, ymax, 0)])
    
    # Visualização
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_aspect('equal')
    # Fundo preto (assume que é o conjunto até prova em contrário)
    ax.set_facecolor('black') 

    print(f"Processando Quadtree até profundidade {args.depth}...")
    
    rectangles_drawn = 0
    
    while queue:
        cx_min, cx_max, cy_min, cy_max, depth = queue.popleft()
        
        # 1. Verifica o retângulo atual
        status = check_rect((cx_min, cx_max), (cy_min, cy_max))
        
        # 2. Decisão
        if status == 0:
            # BRANCO: Garantido fora. Desenhamos um retângulo branco e paramos de subdividir.
            # No matplotlib, desenhamos o patch.
            rect = patches.Rectangle(
                (cx_min, cy_min), cx_max - cx_min, cy_max - cy_min,
                linewidth=0.5, edgecolor='none', facecolor='#eeeeee'
            )
            ax.add_patch(rect)
            rectangles_drawn += 1
            
        elif status == 2:
            # CINZA/INCERTO: Precisamos subdividir se não atingimos o limite
            if depth < args.depth:
                mid_x = (cx_min + cx_max) / 2
                mid_y = (cy_min + cy_max) / 2
                
                # Adiciona os 4 filhos na fila
                queue.append((cx_min, mid_x, cy_min, mid_y, depth+1)) # Inferior esquerdo
                queue.append((mid_x, cx_max, cy_min, mid_y, depth+1)) # Inferior direito
                queue.append((cx_min, mid_x, mid_y, cy_max, depth+1)) # Superior esquerdo
                queue.append((mid_x, cx_max, mid_y, cy_max, depth+1)) # Superior direito
            else:
                # Atingiu limite de resolução. Plota como "Cinza" (borda)
                # Ou deixa transparente (mostrando o fundo preto)
                rect = patches.Rectangle(
                    (cx_min, cy_min), cx_max - cx_min, cy_max - cy_min,
                    linewidth=0, edgecolor='none', facecolor='purple' # Cor da borda
                )
                ax.add_patch(rect)

    print(f"Renderização concluída. Retângulos desenhados: {rectangles_drawn}")
    plt.title("Visualização por Aritmética Intervalar (Quadtree)")
    plt.savefig(args.output, dpi=300, bbox_inches='tight')
    print(f"Salvo em {args.output}")

if __name__ == "__main__":
    main()