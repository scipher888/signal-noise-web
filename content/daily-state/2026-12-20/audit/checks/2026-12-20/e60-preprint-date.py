import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-preprint-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'BSD preprint', 'quote': 'OpenAI posted a preprint on GitHub yesterday'}


def check(ctx):
    return ctx.require('openai', r'OpenAI · December 19, 2026 edition', r'OpenAI Math Release preprint', r'github\.com/openai/math/.*preprints/', note='Edition date matches yesterday; it is not an independent upload timestamp.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
