import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-willison-speculation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': "Willison speculates unreviewed AI-written code may explain Anthropic's telemetry leaks"}


def check(ctx):
    return ctx.require('simonw', r'unintentionally.*sending chat titles.*Sift analytics vendor', r'The open question for me is whether this is a case of Anthropic.s software factory making design decisions and shipping features that had not been critically reviewed', note='Speculation about design decisions and review, not a finding about who wrote the code.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
