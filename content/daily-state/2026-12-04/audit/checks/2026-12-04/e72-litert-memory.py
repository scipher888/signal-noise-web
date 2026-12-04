import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-litert-memory', 'artifact': 'episode', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'quantizes to roughly four to five gigabytes via LiteRT-LM'}


def check(ctx):
    q = ctx.find('medgemma', r'Inference memory\s*~58 GB\s*~18 GB\s*~4[–-]5 GB')
    return ctx.need('medgemma', q, 'The table gives inference memory, not checkpoint size. Verify which quantity the artifact means.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
