# white background -> transparent (only the white connected to the edge), then fit into the old drawing's spot; 320x320 WebP
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
def cut(src, body_png, out, size=320):
    im = np.asarray(Image.open(src).convert('RGB')).astype(np.int16)
    dist = 255 - im.min(axis=2)                        # 0 = pure white
    near = dist < 48
    lab, n = ndimage.label(near)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    alpha = np.full(dist.shape, 255, np.uint8)
    alpha[bg] = np.clip(dist[bg] * 255 // 48, 0, 255).astype(np.uint8)
    # take the white back out of edge pixels (they were mixed with the white background), so no light fringe on dark scenes
    a = alpha.astype(np.float32)[..., None] / 255
    rgb = np.where(a > 0.02, (im - (1 - a) * 255) / np.maximum(a, 0.02), 0)
    rgba = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alpha])
    rgba[alpha < 8] = 0
    # drop small separate blobs (copied sparkles): keep big parts, and parts inside the old drawing's outline (by position)
    old = np.asarray(Image.open(body_png).convert('RGBA'))[..., 3]
    lab2, n2 = ndimage.label(alpha > 24)
    if n2 > 1:
        sizes = ndimage.sum(np.ones_like(alpha), lab2, range(1, n2 + 1))
        big = sizes.max()
        oy0, ox0 = np.where(old > 128)
        sy, sx = alpha.shape[0] / old.shape[0], alpha.shape[1] / old.shape[1]
        # where the old body sits, in this picture's coordinates, roughly (the model centres the creature)
        ys1, xs1 = np.where(lab2 == (np.argmax(sizes) + 1))
        cyb, cxb = (ys1.min() + ys1.max()) / 2, (xs1.min() + xs1.max()) / 2
        hh, hw = (ys1.max() - ys1.min()) * 0.62, (xs1.max() - xs1.min()) * 0.75
        for i in range(n2):
            yy, xx = np.where(lab2 == i + 1)
            near = abs(yy.mean() - cyb) < hh and abs(xx.mean() - cxb) < hw
            if sizes[i] < big * 0.04 and not near:
                rgba[lab2 == i + 1] = 0; alpha[lab2 == i + 1] = 0
    ys, xs = np.where(alpha > 128)
    new = Image.fromarray(rgba).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    oy, ox = np.where(old > 128)
    k = size / old.shape[0]
    ow, oh = (ox.max() - ox.min() + 1) * k, (oy.max() - oy.min() + 1) * k
    s = min(ow / new.width, oh / new.height)
    nw, nh = max(1, round(new.width * s)), max(1, round(new.height * s))
    new = new.resize((nw, nh), Image.LANCZOS)
    cx = (ox.min() + ox.max() + 1) / 2 * k; bot = (oy.max() + 1) * k
    canvas = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    canvas.alpha_composite(new, (round(cx - nw / 2), round(bot - nh)))
    canvas.save(out, 'WEBP', quality=80, method=6, alpha_quality=90)
    return os.path.getsize(out)
if __name__ == '__main__':
    print(cut(*sys.argv[1:4]))
