import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-workspace', 'artifact': 'takeaways', 'type': 'qualifier', 'story': "PewDiePie's Ajax-9B release", 'quote': 'for his Odysseus workspace'}


def check(ctx):
    return ctx.require('vishalsingh2972', r'it was trained using DeepSeek V4 Flash to power his self-hosted AI workspace, Odysseus')


if __name__ == '__main__':
    run_cli(CLAIM, check)
