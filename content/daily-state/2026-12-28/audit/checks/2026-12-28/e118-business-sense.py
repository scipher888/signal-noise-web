import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-business-sense', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Desktop device check', 'quote': 'fighting account farms makes business sense'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'to help us catch account farms'), 'Business judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
