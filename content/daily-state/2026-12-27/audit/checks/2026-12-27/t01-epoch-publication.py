import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-epoch-publication', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Open-model frontier gap', 'quote': 'Epoch AI reported on December 22'}


def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026', r'Avery Yen \(2026\).*epoch\.ai/data-insights/laptop-open-models-eci-gap')


if __name__ == '__main__':
    run_cli(CLAIM, check)
