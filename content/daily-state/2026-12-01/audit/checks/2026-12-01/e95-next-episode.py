import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-next-episode', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'The sources do not establish the next episode’s schedule.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
