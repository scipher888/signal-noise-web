import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-episode-identity', 'artifact': 'episode', 'type': 'attribution', 'story': 'Conclusion', 'quote': 'the Daily State of AI for Saturday, January second'}


def check(ctx):
    return ctx.need(None, None, 'Need episode publication metadata establishing the title and date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
