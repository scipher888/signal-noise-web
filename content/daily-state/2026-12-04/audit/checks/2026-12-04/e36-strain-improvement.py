import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-strain-improvement', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'four point eight percent on plastic strain'}


def check(ctx):
    return ctx.require('mistral', r'more accurate than the specialists, by 2\.7% for displacement and 4\.8% for plastic strain')


if __name__ == '__main__':
    run_cli(CLAIM, check)
