import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-prompt-caution', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'Rohit Krishnan cautioned that without seeing the prompts, observers cannot separate drift from steering'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'until we see what the prompts were I.m not sure we know much.*beyond agents drifted'), 'The post expresses uncertainty; review whether the more specific drift-versus-steering gloss is fair.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
