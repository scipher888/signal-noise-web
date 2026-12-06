import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-replibench-team', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': "researchers behind the UK AI Security Institute's RepliBench"}


def check(ctx):
    return ctx.require('framing', r'TechCrunch reporting citing.*UK AISI RepliBench', note='The scan identifies the benchmark and institute; attribution of a specific conclusion to its researchers is checked separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
