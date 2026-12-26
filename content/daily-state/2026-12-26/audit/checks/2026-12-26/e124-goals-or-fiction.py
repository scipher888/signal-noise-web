import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-goals-or-fiction', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'whether paired-chat dark fiction reflects genuine goal formation or merely unanchored role-play that cleaner post-training already tames'}


def check(ctx):
    return ctx.need('multi', ctx.find('multi', r'play-acting bad behavior.*goal-directed learned skills'), 'Transcript grades cannot distinguish these mechanisms or establish a causal effect of post-training.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
