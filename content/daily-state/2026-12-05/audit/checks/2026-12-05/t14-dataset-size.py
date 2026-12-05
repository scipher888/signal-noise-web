import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-dataset-size', 'artifact': 'takeaways', 'type': 'number', 'story': 'Atlantic-CC dataset', 'quote': '17.1-trillion-token Atlantic-CC dataset'}


def check(ctx):
    return ctx.require('atlantic', r'Atlantic-CC is a 17\.1T-token open pretraining dataset')


if __name__ == '__main__':
    run_cli(CLAIM, check)
