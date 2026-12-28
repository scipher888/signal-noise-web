import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-leadership-governance', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'leadership has already rejected handing governance to machines'}


def check(ctx):
    return ctx.require('anthropic2', r'CEO Dario Amodei fired off a lengthy rebuttal', r'I think turning over governance to AI is a terrible idea', r'Anthropic reiterated Monday that humans should make political decisions through democratic institutions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
