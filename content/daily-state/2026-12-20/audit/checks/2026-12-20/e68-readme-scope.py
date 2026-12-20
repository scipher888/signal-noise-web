import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-readme-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'BSD preprint', 'quote': 'the readme notes the leading coefficient stays undetermined in general and points to a Lean guide for formalization scope'}


def check(ctx):
    return ctx.require('openai', r'The rank equality leaves the leading coefficient undetermined in general', r'See the Lean guide for the scope of the formalization')


if __name__ == '__main__':
    run_cli(CLAIM, check)
