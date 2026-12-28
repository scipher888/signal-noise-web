import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-critics-win', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Desktop device check', 'quote': 'the critics win cleanly'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Some critics were harsher'), 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
