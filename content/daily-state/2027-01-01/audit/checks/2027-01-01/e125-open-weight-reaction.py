import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-open-weight-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'Open-weight commentators hailed a four-person American team challenging closed labs'}


def check(ctx):
    return ctx.need('drtomslens', ctx.find('drtomslens', r'if 4 people can build something like this for under \$8M, closed AI labs could be in serious trouble'), 'One commentator supports the competitive reaction, but the sentence does not establish team nationality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
