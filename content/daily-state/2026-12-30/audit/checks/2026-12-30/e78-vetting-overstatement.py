import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-vetting-overstatement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "failed to vet Navon's public record"}


def check(ctx):
    return ctx.support_or_contradict('wallyrashid', r'Anthropic failed to vet Navon', r'Anthropic has not stated whether it knew about Navon.s statements when it invited him', 'Lack of disclosure does not establish failure to vet.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
