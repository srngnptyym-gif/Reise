# Der Zeitungsstapel: Maße und Landezeiten (gemeinsam für Bild und Münzen)
import numpy as np
HOEHE, N_ALT, N_NEU, SEK_Z = .115, 5, 5, 4.2; N_ZT = N_ALT + N_NEU; r_ = np.random.default_rng(4); ZB = [(r_.normal(0, .06), r_.normal(0, .05), r_.normal(0, .035)) for _ in range(N_ZT)]; ZB[-1] = (0, 0, .02); ZT = [-1.] * N_ALT + [.22 + .33 * i for i in range(N_NEU)]; OBEN = N_ZT * HOEHE
