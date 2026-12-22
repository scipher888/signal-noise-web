import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-pulling-ladder', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'looks less like public protection and more like pulling up the ladder, especially with trust already strained by past unannounced downgrades'}


def check(ctx):
    return ctx.need('anthropic22', ctx.find('anthropic22', r'in June, we launched a safeguard that weakened Claude.s responses without telling users'), 'The prior safeguard is documented; motive and trust are interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
