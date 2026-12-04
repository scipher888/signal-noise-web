import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-stress-probes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'places stress probes on the front rails'}


def check(ctx):
    return ctx.require('mistralai', r'We isolated the front rails and set probes to read the stress')


if __name__ == '__main__':
    run_cli(CLAIM, check)
