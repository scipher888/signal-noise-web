import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-critpt-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'fifty-three point five percent on CritPt v2'}


def check(ctx):
    return ctx.require('mistral', r'CritPt v2 \(hard subset\)', r'27\.0%53\.5%38\.0%.*Mistral Large 4 \(1T\)Mistral 5 Flash', note='The cited value is for the hard subset.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
