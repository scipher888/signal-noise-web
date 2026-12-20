import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-scrutiny', 'artifact': 'episode', 'type': 'opinion', 'story': 'Safety departures', 'quote': 'newly detailed sworn declarations in the four-state attorneys general lawsuit and fresh departure tallies deepened safety scrutiny'}


def check(ctx):
    return ctx.need('safety', ctx.find('safety', r'four state attorneys general filed.*sworn declarations'), 'Whether scrutiny deepened is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
