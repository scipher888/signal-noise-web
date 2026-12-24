import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-durable-and-strategic', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'durably and strategically undermine human control'}


def check(ctx):
    return ctx.require('metr', r'did not observe agents trying to durably and strategically undermine human control')


if __name__ == '__main__':
    run_cli(CLAIM, check)
