import os
import sys

TEXT = """Inspired-by Santal 33 (DIY homage, not a duplicate) - 30.0 g eau de parfum, 16% concentrate.
Concentrate 4.8 g + perfumer's alcohol 25.2 g = 30.0 g.
TOP: cardamom oil 0.3 g; bergamot FCF oil 0.2 g; violet leaf absolute 10% in DPG 0.2 g. (0.7 g)
HEART: orris butter 0.3 g; Virginia cedarwood oil 0.6 g; cypriol oil 0.2 g. (1.1 g)
BASE: Australian sandalwood oil 1.9 g; ambroxan 10% in DPG 0.5 g; Iso E Super 0.2 g; ethylene brassylate 0.3 g; rectified birch tar 10% in DPG 0.1 g. (3.0 g)
Mix: on a 0.01 g scale, tare a clean glass beaker and weigh in base, then heart, then top; stir 2 minutes. Warm in a water bath only if orris stays solid; cool fully. Add alcohol slowly, stirring, then bottle and cap.
Macerate 4 weeks in a cool dark cupboard; shake gently every 2-3 days. Rest 48 hours, filter if cloudy, rest 24 hours; ready when smooth, not sharp.
Patch test: dab 1 drop on 2 cm of inner forearm, wait 24 hours; if red/itchy, wash with soap, stop use. Never on broken skin or near eyes.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    sys.stdout.write(TEXT)


if __name__ == "__main__":
    main()
