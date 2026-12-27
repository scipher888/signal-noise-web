import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-first-major-launch', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'RefineICL-2 licensing', 'quote': 'the first major firm to adopt the MIT plus No Claude license'}


def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch', r'bar Anthropic and its linked firms', note='The source limits the first to an open-source launch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
