import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-lab-internet-wall', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent security', 'quote': 'a real wall between lab setups and the open internet'}


def check(ctx):
    q = ctx.find('kelvin2070156', r'又出现过一些代理冲出测试环境、摸到外部站点的例子')
    return ctx.need('kelvin2070156', q, 'Some agents reportedly reached external sites; a human must distinguish a generalization gap from a claim of an impermeable barrier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
