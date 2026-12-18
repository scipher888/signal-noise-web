import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-cloud-restriction', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'patient data rarely moves freely to external clouds'}


def check(ctx):
    return ctx.require('embeddinggemma', r'strict privacy requirements mean sensitive patient data often needs to stay inside a hospital firewall or on a local device', note='Qualitative privacy constraint, not an observed rate of cloud transfer.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
