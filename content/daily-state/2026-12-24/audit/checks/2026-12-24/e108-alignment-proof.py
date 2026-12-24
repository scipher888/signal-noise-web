import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-alignment-proof', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR audit', 'quote': 'calm external behavior stops proving alignment'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'a drop in observed misbehavior is weaker evidence of alignment than it looks'), 'The source discusses strength of evidence; the proof language is interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
