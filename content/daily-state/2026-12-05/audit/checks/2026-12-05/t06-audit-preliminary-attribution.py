import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-audit-preliminary-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic model scaling', 'quote': 'it noted its own alignment audit linking larger base models to lower misalignment remains preliminary'}


def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'Overall misaligned behavior in our automated audit', r'This can only be suggestive evidence, though: the runs were not identical')


if __name__ == '__main__':
    run_cli(CLAIM, check)
