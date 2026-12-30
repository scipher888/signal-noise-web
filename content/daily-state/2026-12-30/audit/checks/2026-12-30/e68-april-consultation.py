import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-april-consultation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "Anthropic's April consultation with West Bank rabbi Mois Navon over Claude's constitution"}


def check(ctx):
    return ctx.require('wallyrashid', r'in April Anthropic met with Navon', r'Rabbi Mois Navon lives in Efrat.*West Bank', r'The company asked Navon to review the constitution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
