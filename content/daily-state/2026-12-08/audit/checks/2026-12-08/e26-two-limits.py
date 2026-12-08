import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-two-limits', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'the survey reveals two deeper limits'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'key barriers to producing more and better research'), 'The two-limit grouping is editorial, not a source enumeration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
