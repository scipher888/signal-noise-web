import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-hallucination-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra hallucinations', 'quote': "Artificial Analysis reports that Astra's hallucination rate on its Omniscience test jumped five points to sixty-four percent"}


def check(ctx):
    return ctx.require('gpt2', r'Its AA-Omniscience hallucination rate rises 5 points to 64%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
