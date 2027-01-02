import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-revenue-causality', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': "He notes coding via verifiable reinforcement learning unlocked Anthropic's surge from one billion dollars in January twenty twenty-five run-rate revenue to eighty-one billion by October ahead of its November IPO"}


def check(ctx):
    q = ctx.find('simonw', r'This revenue growth appears to be almost entirely driven by Claude Code')
    return ctx.fail('simonw', q, 'The review discusses verifiable rewards and attributes the growth tentatively to Claude Code; it does not establish the stated direct causal link.') if q else ctx.need('simonw', q, 'Verify the causal attribution and figures separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
