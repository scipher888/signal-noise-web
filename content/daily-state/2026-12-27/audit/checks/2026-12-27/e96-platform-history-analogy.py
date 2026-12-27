import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-platform-history-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'much as hardware and platform giants have funded open software for decades to expand underlying compute demand'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Nvidia wants a diverse computing ecosystem'), 'The historical comparison, duration, and motives are not established by the supplied sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
