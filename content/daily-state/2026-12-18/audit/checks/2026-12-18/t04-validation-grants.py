import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-validation-grants', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic conjecture catalog', 'quote': 'up to one hundred million dollars in validation grants'}


def check(ctx):
    return ctx.require('anthropicai', r'providing up to \$100m in grant funding for scientists to test them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
