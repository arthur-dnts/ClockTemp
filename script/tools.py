"""
# This file is part of ClockTemp, licensed under the GNU General Public License v3.
# See <https://www.gnu.org/licenses/> for details.
"""

import curses

class Colors:
    color_map = {
        "default": -1, # terminal default color (transparent)
        "white": curses.COLOR_WHITE,
        "black": curses.COLOR_BLACK,
        "red": curses.COLOR_RED,
        "yellow": curses.COLOR_YELLOW,
        "green": curses.COLOR_GREEN,
        "cyan": curses.COLOR_CYAN,
        "blue": curses.COLOR_BLUE,
        "magenta": curses.COLOR_MAGENTA
    }

class Keys:
    # Spec
    ESC = 27
    SPACE = 32
    TAB = 9
    DOT = 46
    COMMA = 44
    LESS = 60
    GREATER = 62
    QUESTION = 63

    # Letters
    A=65
    B=66
    C=67
    D=68
    E=69
    F=70
    G=71
    H=72
    I=73
    J=74
    K=75
    L=76
    M=77
    N=78
    O=79
    P=80
    Q=81
    R=82
    S=83
    T=84
    U=85
    V=86
    W=87
    X=88
    Y=89
    Z=90
    a=97
    b=98
    c=99
    d=100
    e=101
    f=102
    g=103
    h=104
    i=105
    j=106
    k=107
    l=108
    m=109
    n=110
    o=111
    p=112
    q=113
    r=114
    s=115
    t=116
    u=117
    v=118
    w=119
    x=120
    y=121
    z=122
