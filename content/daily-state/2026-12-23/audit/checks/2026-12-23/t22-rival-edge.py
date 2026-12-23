import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't22-rival-edge', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'closed rivals Muse Wonder Full and Gemini four Argon ahead'}


def check(ctx):
    return ctx.require('mistral', r'53\.5%38\.0%42\.0%49\.5%52\.5%56\.5%.*Mistral 5 Flash.*Muse Wonder Full', r'73\.3%38\.4%41\.6%60\.8%63\.2%71\.2%74\.4%.*Mistral 5 Flash.*Gemini 4 Argon', note='Respectively on CritPt hard subset and RiemannBench.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
