"""A1d cloth finish in house units. One pattern for the source and all three game LODs.
No live cloth, new materials, textures or additional game nodes."""
from math import cos, exp, pi, sin, tau


def smooth01(t):
    t = max(0., min(1., t))
    return t * t * (3. - 2. * t)


def panel(u, t, side, u0, u1, top, bottom, plane, axis):
    """u is unstretched cloth width, t falls from the rail. Three folds survive at the hem.
    Rail and sight line stay put; the two halves lean *away* from the opening at the tie.
    A shallow scallop follows the actual valley instead of decorating a straight rectangle.
    """
    waist = exp(-((t - .61) / .21) ** 2)
    fall = smooth01((t - .57) / .43)
    width = (u1 - u0) * (1. - .34 * waist + .15 * fall)
    along = (u0 + u1) * .5 + (u - .5) * width - side * .039 * waist
    phase = 3 * (u + .027 * sin(pi * u) * sin(2.8 * t + side * .65))
    roll = cos(tau * phase)
    relief = (.030 + .016 * fall - .010 * waist) * (roll + .12 * cos(2 * tau * phase))
    height = top + (bottom - top) * t + fall * (.026 * (.5 + .5 * roll) + .019 * side * (u - .5))
    # The front wall hangs inside +z, and the side wall inside -x.
    depth = plane + (-relief if axis == 'x' else relief)
    return (along, height, depth) if axis == 'x' else (depth, height, along)


def bed_point(name, x, y, z):
    """Blender object-local coordinates: x along bed, -y across, z up. Preserve node pivots.
    Fold the knitted runner over the near rail; let a single broad roll die into its corner.
    Pillows taper to a pinched perimeter and seat against each other, not a hard white square.
    """
    if name == 'Blanket':
        u, v = x / .11, -y / .33
        apron = smooth01((v - .45) / .55)
        # Widen first to meet the mattress edge, then drop the free end outside it.
        across = -y + .124 * smooth01((v - .30) / .47)
        drop = .123 * smooth01((v - .80) / .20)
        roll = .029 * exp(-((u + .34 - .20 * v) / .33) ** 2) * (.62 + .38 * cos(v * 1.8))
        pleat = .025 * apron * sin(pi * (u + .18))
        return x + .009 * apron, -(across + pleat), z - drop + roll - .007 * apron * u
    a, b, h = (.12, .21, .045) if name == 'Pillow1' else (.10, .20, .04)
    u, v, w = x / a, -y / b, z / h
    crown = max(0., 1. - u * u) * max(0., 1. - v * v)
    edge = max(abs(u), abs(v))
    seam = exp(-((w + .06) / .24) ** 2) * smooth01((edge - .63) / .34)
    # Rounded tips with a slightly diagonal low ridge where filling meets the bound seam.
    xx = x * (1. - .13 * v**4 - .05 * seam)
    yy = y * (1. - .10 * u**4 - .04 * seam)
    top = smooth01((w + .15) / .78)
    scallop = .007 * exp(-((u - .58 + .21*v) / .23)**2) * exp(-((v - .70) / .37)**2)
    zz = z + top * (.013 * crown - scallop) - (.008 if name == 'Pillow1' else .003)
    return xx, yy, zz
