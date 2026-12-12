import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-tradeoff-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra tradeoffs', 'quote': 'a clear tradeoff emerges'}


def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%'), 'Assess the editorial characterization of the tradeoff.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
