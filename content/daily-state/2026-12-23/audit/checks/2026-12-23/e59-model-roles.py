import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-model-roles', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'described using Claude Opus five point five and Fable five point one to build hundreds of thousands of lines of open-source C++ and Python simulation code and optimize the CAL axion dark-matter detector'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Fable 5\.1.*(?:build the code|optimize the layout)', r'I prompted Claude Fable 5\.1 and gave it all my work in progress', 'The Fable example is a theory proof, distinct from the Opus coding and detector optimization described in the post.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
