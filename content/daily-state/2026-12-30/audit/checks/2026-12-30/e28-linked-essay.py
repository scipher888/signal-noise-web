import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-linked-essay', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'his linked essay argues competitive disincentives leave the industry behind nation-state threats without coordinated standards'}


def check(ctx):
    return ctx.require('deepmind2', r'years from being able to defend AI technologies against well-resourced attacks by countries like China and Russia', r'a disincentive to get far ahead of everyone else on security', r'coordinated (?:security )?standards', note='The essay calls for coordination; verify whether it specifically proposes standards and is the linked essay.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
