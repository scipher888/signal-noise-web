import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-industry-copying', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok distillation', 'quote': "Musk's point about industry copying holds a grain of truth"}


def check(ctx):
    return ctx.need('ric_rtp', ctx.find('ric_rtp', r'Elon has said under oath that this kind of copying is standard practice'), 'The source supports the attribution, not the editorial evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
