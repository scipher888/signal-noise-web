import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-bottleneck-causality', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude Code trial', 'quote': 'because data access and writing remained the main bottlenecks'}


def check(ctx):
    q = ctx.find('anthropic', r'These null results.*could reflect the limited range of research tasks')
    if q:
        return ctx.fail('anthropic', q, 'The source offers a possible explanation and reports perceived bottlenecks; it does not establish causality.')
    return ctx.need('anthropic', None, 'Verify whether the causal explanation was tested.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
