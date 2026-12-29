import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-orosz-trial-reasons', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'Author Gergely Orosz started a week-long trial dropping Anthropic products over device checks, strict Opus five point six guardrails, and ignored prompts.'}


def check(ctx):
    return ctx.require('gergelyorosz', r'Independent engineering author', r'Running an experiment: I won.t use Claude\s*\(or any Anthropic product\) for the next week', r'spyware shipped on Claude Desktop', r'guardrails on Opus 5\.6', r'more reports of Claude ignoring your prompt', note='Ignored prompts were cited as reports, not independently established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
