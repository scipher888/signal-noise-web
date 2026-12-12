import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-command-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent calibration', 'quote': 'fire off four times as many commands as a human security specialist'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'GPT-5\.6 Sol ran exactly four times as many commands as the human expert', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert', 'The specific comparison is nearly fourfold, not exactly fourfold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
