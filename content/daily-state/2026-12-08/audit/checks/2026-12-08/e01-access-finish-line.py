import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-access-finish-line', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Introduction', 'quote': 'When teams talk about AI productivity, they usually treat model access as the finish line'}


def check(ctx):
    return ctx.need(None, None, 'The sources do not measure how teams usually talk about AI productivity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
