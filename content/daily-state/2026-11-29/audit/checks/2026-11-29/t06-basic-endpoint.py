import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-basic-endpoint', 'artifact': 'takeaways', 'type': 'number', 'story': 'Monitor study', 'quote': '0.2 percent under basic prompts'}


def check(ctx):
    return ctx.require('uk2', r'monitor missed 0\.2% of successful attacks from a basic prompting method')


if __name__ == '__main__':
    run_cli(CLAIM, check)
