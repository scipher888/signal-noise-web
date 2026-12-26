import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-hallucination-reduction', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ling-3.3-flash', 'quote': 'cutting hallucinations forty percent on AA-Omniscience'}


def check(ctx):
    return ctx.require('ling', r'On AA-Omniscience, it reduces the hallucination rate by 40%, from 34\.7% to 20\.8%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
