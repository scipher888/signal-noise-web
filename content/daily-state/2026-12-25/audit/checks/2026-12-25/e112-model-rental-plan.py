import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-model-rental-plan', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'Nvidia will become a frontier AI model company and rent chips wherever end-use questions arise'}


def check(ctx):
    return ctx.require('nvidia', r'Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist', r'Huang said of chips wherever end-use questions exist', note='Executive statement, not confirmation of implementation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
