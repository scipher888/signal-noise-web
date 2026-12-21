import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-safety-branding', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeClaude backlash', 'quote': 'silent product downgrades behind safety branding'}


def check(ctx):
    return ctx.need('addysein2441', ctx.find('addysein2441', r'invisible safeguard in June that silently weakened answers'), 'The post alleges silent weakening; “behind safety branding” adds an editorial interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
