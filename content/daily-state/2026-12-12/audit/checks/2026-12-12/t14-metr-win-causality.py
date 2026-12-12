import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-metr-win-causality', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR case studies', 'quote': 'METR found AI agents beat humans through nearly fourfold command speed rather than stealth'}


def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'This is command count across separate runs against Opus 5. It is not a measured speed ratio or proof that the ratio caused a win over humans.') if q else ctx.need('metr', None, 'Verify the metric, design, and attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
