import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-self-reported', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus', 'quote': 'the bans and benchmarks are self-reported'}


def check(ctx):
    return ctx.require('starplatinum_', r'claims about OpenAI bans and benchmarks rely on the creator.s video and model release')


if __name__ == '__main__':
    run_cli(CLAIM, check)
