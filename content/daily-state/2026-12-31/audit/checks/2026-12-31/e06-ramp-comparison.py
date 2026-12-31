import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-ramp-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': 'a Ramp security audit comparing DeepSeek against frontier labs'}


def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories', r'DeepSeek identified 3 times as many potential vulnerabilities', r'OpenAI and Anthropic’s models ran out of budget')


if __name__ == '__main__':
    run_cli(CLAIM, check)
