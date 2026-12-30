import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-updated-terms', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic retention terms', 'quote': 'updated support terms'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'If you negotiated zero data retention with Anthropic, I.d suggest you take a minute and read this help article'), 'Verify the update against dated versions of the retention terms, not the separate Umber Finch support update.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
