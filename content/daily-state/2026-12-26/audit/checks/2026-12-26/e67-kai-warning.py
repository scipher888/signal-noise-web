import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-kai-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': "OpenAI alignment lead Kai also cautioned Anthropic's Julia that working closely with human-seeded agent ensembles risks a slippery slope normalizing failures"}


def check(ctx):
    return ctx.require('metr', r'Julia \(Anthropic\):.*each one was created first by a human, or by another ensemble in coordination with a human', r'Kai \(Head of Alignment, OpenAI\):.*slippery slope', r'proximity that gives us better intuition.*more susceptible to normalizing their failures', r'julia \(responding to Kai.s OP\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
