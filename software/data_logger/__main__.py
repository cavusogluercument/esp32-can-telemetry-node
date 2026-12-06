import argparse
from . import export
from software.can_simulator import SCENARIOS

def main():
    p=argparse.ArgumentParser(description='Export a simulated telemetry session to CSV')
    p.add_argument('output'); p.add_argument('--cycles',type=int,default=60)
    p.add_argument('--scenario',choices=SCENARIOS,default='normal')
    p.add_argument('--fault-start',type=int,default=0); p.add_argument('--fault-length',type=int)
    a=p.parse_args()
    try: print('Session:',export(a.output,a.cycles,a.scenario,a.fault_start,a.fault_length))
    except (ValueError,OSError) as e: p.error(str(e))
if __name__=='__main__': main()
