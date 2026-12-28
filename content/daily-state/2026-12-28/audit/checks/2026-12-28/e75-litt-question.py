import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-litt-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': "who asked why Claude's updated Monday constitution bars killing a large fraction of humanity rather than any human"}


def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution, instructing its AI never to kill or disempower .a large fraction of humanity', r'University of Toronto math professor Daniel Litt with a question about smaller fractions', note='Checks Litt’s question about the wording, not an inference that other killings are permitted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
