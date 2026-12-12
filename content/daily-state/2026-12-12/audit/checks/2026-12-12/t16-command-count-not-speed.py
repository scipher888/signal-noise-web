import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-command-count-not-speed', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR case studies', 'quote': 'nearly fourfold command speed'}


def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'Nearly fourfold refers to the number of commands, not commands per unit of time.') if q else ctx.need('metr', None, 'Verify the unit of measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
