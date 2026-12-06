"""Cloth finish in house units. One pattern for the source and all three game LODs.
No live cloth, new materials, textures or additional game nodes."""
from math import cos, exp, pi, sin, tau


def smooth01(t):
    t = max(0., min(1., t))
    return t * t * (3. - 2. * t)


def tie_at(side):
    return .61 + (1. / 12. if side < 0 else 0.)


def panel(u, t, side, u0, u1, top, bottom, plane, axis):
    """u is unstretched cloth width, t falls from the rail. Three folds survive at the hem.
    Rail and sight line stay put; the two halves lean *away* from the opening at the tie.
    A shallow scallop follows the actual valley instead of decorating a straight rectangle.
    """
    tie = tie_at(side)
    # Resample the original sewing pattern, not its width. Both inner edges have
    # the same throw as before; only the height at which each reaches it changes.
    s = .61 * t / tie if t <= tie else .61 + .39 * (t - tie) / (1. - tie)
    waist = exp(-((s - .61) / .21) ** 2)
    fall = smooth01((s - .57) / .43)
    width = (u1 - u0) * (1. - .34 * waist + .15 * fall)
    along = (u0 + u1) * .5 + (u - .5) * width - side * .039 * waist
    # One outer flute hangs nearer the plumb line below the lower tie. Shift its
    # interior rib back towards the rail position, never the selvedges or sight line.
    if side < 0:
        outer_rib = smooth01((u - .5) / .3) * sin(pi * u)
        straight = (u0 + u1) * .5 + (u - .5) * (u1 - u0)
        along += (straight - along) * .85 * outer_rib
    phase = 3 * (u + .027 * sin(pi * u) * sin(2.8 * s + side * .65))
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
        # The free end is +v. Start the fold at the turn over the rail and run it
        # diagonally back onto the mattress for a third of the cut width. A crest
        # with a small shadow-facing valley, not a sine wave across the runner.
        inward = (1. - v) / 2.
        reach = smooth01((.38 - inward) / .29)
        centre = -.65 + 3.45 * inward
        roll = reach * (.049 * exp(-((u - centre) / .36) ** 2)
                        - .009 * exp(-((u - centre - .44) / .29) ** 2))
        # Pull the near long edge locally through one folded thickness. Moving
        # the two edges differently breaks the parallel outline without thinning it to zero.
        gather = .048 * exp(-((inward - .17) / .11) ** 2) * smooth01((u + .65) / 1.65)
        pleat = .025 * apron * sin(pi * (u + .18))
        return x + .009 * apron - gather, -(across + pleat), z - drop + roll - .007 * apron * u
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
    if name == 'Pillow1':
        # One exposed corner facing the foot and aisle settles into the mattress.
        # Compress towards the underside, rather than driving the underside through it.
        touch = smooth01((u - .25) / .65) * smooth01((v - .18) / .73)
        zz -= .018 * touch * smooth01((w + .60) / 1.1)
    return xx, yy, zz
