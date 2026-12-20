import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-softened-findings', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Court filings', 'quote': 'OpenAI softened safety findings'}


def check(ctx):
    return ctx.support_or_contradict('safety', r'OpenAI softened (?:the )?safety findings', r'He said safety researchers were asked to frame evidence.*in a more positive light in public-facing reports', 'Korbak alleges a request to present evidence more positively, not an established change to the findings themselves.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
