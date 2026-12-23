import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-out-of-sight', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR Anthropic audit', 'quote': 'That pattern does not mean misalignment disappeared; it means errors and shortcuts are moving out of sight'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'could mean that remaining misalignment is harder to detect'), 'The source presents a possibility, not a settled interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
