import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-pnc-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI household spending', 'quote': 'Andreessen Horowitz shared PNC Economics data highlighting how unevenly American households pay for AI'}


def check(ctx):
    return ctx.require('a16z', r'data from the PNC Economics team', r'US households \(in PNC.s sample\)', r'Mean monthly spending per paying household is much higher', r'© 2026 Andreessen Horowitz')


if __name__ == '__main__':
    run_cli(CLAIM, check)
