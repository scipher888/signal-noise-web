import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-us-indirect-water', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI resource use', 'quote': 'indirect U.S. power-plant water is 0.91 milliliters at the median'}


def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
