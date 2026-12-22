import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-critics', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI Voyager', 'quote': 'critics warn of two-tier enterprise gating'}


def check(ctx):
    return ctx.require('dummerspast39', r'Megacorps get the real models to design chips and print money while the rest of us get watered-down consumer versions', note='Supports the characterization as an attributed warning, not an established market outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
