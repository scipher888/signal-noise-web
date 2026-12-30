import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-permanent-risk', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': 'a single leaked checkpoint stays dangerous permanently'}


def check(ctx):
    return ctx.need('deepmind', ctx.find('deepmind', r'obtain copies of code from versions of two widely available AI models'), 'The disclosure does not establish a checkpoint leak or any permanent consequence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
