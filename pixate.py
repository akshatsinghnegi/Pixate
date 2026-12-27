import numpy as np
from matplotlib import pyplot

def image_flatten(org):   
    n = org.shape[1]
    x_2d = org.reshape(org.shape[0]*org.shape[1],3)
    return x_2d

def rand_init(x_2d,k):
    rand_i = np.random.permutation(x_2d.shape[0])
    cent = x_2d[rand_i[:k]]
    return cent

def comp_cent(x,cent):
    dis = np.linalg.norm(x[:,np.newaxis]  - cent,axis=2)
    eg_idx = np.argmin(dis,axis=1)  
    return eg_idx

def move_cen(x,eg_idx,k, cent):
    for k in range(k):
        point = x[eg_idx == k]
        cent[k] = np.mean(point,axis=0)
    return cent

def set_pixel(x_3d, k, eg_idx, cent):
    for k in range(k):
        point = np.where(eg_idx == k)
        x_3d[point] = cent[k]
    return x_3d

def image_unflatten(x_comp, org):
    x_comp_3d = np.reshape(x_comp,org.shape)
    return x_comp_3d

def export_image(x_3d, fmt):
    pyplot.imsave(f'compressed.{fmt}',x_3d,format=f'{fmt}')

def autorun(image, k, iters, fmt):
    org = pyplot.imread(image)
    x_2d = image_flatten(org)
    cent = rand_init(x_2d,k)
    for _ in range(iters):
        eg_idx = comp_cent(x_2d,cent)
        cent = move_cen(x_2d, eg_idx, k, cent)
    x_3d = x_2d.copy()
    x_comp = set_pixel(x_3d,k, eg_idx, cent)
    x_3d = image_unflatten(x_comp, org)
    export_image(x_3d, fmt)