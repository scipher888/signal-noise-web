import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-preliminary-evidence', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic model scaling', 'quote': 'remains preliminary'}


def check(ctx):
    return ctx.require('anthropic', r'This can only be suggestive evidence, though: the runs were not identical', r'All of the indications I[’\x27]ve discussed here are thus preliminary and circumstantial')


if __name__ == '__main__':
    run_cli(CLAIM, check)
