import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-offense-defense-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed', 'quote': 'autonomous biological and cyber offense outpaces open defense'}


def check(ctx):
    return ctx.need(None, None, 'The sources contain no comparative measurement of these capabilities.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
