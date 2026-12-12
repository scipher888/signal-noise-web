import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-speed-versus-stealth', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'METR case studies', 'quote': 'through nearly fourfold command speed rather than stealth'}


def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'The comparison measures volume, not speed, and does not isolate command volume from stealth as a cause.') if q else ctx.need('metr', None, 'Verify measurement and causality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
