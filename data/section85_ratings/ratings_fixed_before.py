"""Ratings written down before any toy was run (31 December 2026). One reader's judgment, on purpose in plain sight.

EVIDENCE: how each result bears on each theory, -2 (strongly against) to +2 (strongly for), 0 where the theory is silent.
AUTHOR: how each theory sits with nine points of the author's picture, +1 fits, 0 silent, -1 clashes.
"""
THEORIES = ["Orch OR", "Observer", "IIT", "Workspace", "Free energy", "Recurrent", "Higher order", "Illusionism",
            "Affect", "Panpsychism", "Consciousness first"]

EVIDENCE = {
    "one dose of a tubule stabiliser delays going under (rats 2024, mice 2026)": [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "two weeks of one brings it on sooner (mice 2025)":                         [-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "underground detectors shut out the simplest gravity collapse":             [-2, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "Cogitate 2025: no flash at the end, no lasting synchrony":                  [0, 0, -1, -2, 0, 0, -1, 0, 0, 0, 0],
    "two re-analyses in 2026 find the flash":                                   [0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0],
    "front of the brain silent when no report is asked (2026)":                 [0, 0, 1, -2, 0, 2, -2, 0, 0, 0, 0],
    "signal strength in mid vision decides what counts as real (2025)":          [0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0],
    "unattended things look stronger than they are judged (2026)":              [0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 0],
    "deep thalamus leads the front of the brain (2025)":                        [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    "phi of small circuits falls in dreamless sleep (2026)":                     [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    "a cut brain still answers as one person (2017, 2025)":                      [0, 0, -1, 0, 0, 0, 0, 0, 1, 0, 1],
    "oddness across time is noticed only by the conscious (2009)":               [0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
}

AUTHOR_POINTS = ["one thing beneath, everything from it", "consciousness is part of it, not made by brains",
                 "consciousness is a small sliver of it", "matter and spacetime emerge from it",
                 "the brain does not receive or filter it", "consciousness is not self-awareness",
                 "awareness varies, consciousness doesn't", "it can go on without a body",
                 "it may have emergent levels"]
AUTHOR = {
    "Orch OR":             [0, 1, 0, 0, 1, 1, 0, 0, 0],
    "Observer":            [0, 1, 0, 0, 1, 0, 0, 0, 0],
    "IIT":                 [-1, 1, 0, 1, 1, 1, -1, -1, 1],
    "Workspace":           [0, -1, 0, 0, 1, -1, 0, -1, 0],
    "Free energy":         [0, -1, 0, 0, 1, 0, 0, -1, 1],
    "Recurrent":           [0, -1, 0, 0, 1, 1, 0, -1, 0],
    "Higher order":        [0, -1, 0, 0, 1, -1, 0, -1, 1],
    "Illusionism":         [0, -1, -1, 0, 1, -1, -1, -1, 0],
    "Affect":              [0, -1, 0, 0, 1, 1, 0, -1, 1],
    "Panpsychism":         [-1, 1, 0, -1, 1, 1, 1, 1, 1],
    "Consciousness first": [1, 1, -1, 1, 1, 1, 1, 1, 1],
}
