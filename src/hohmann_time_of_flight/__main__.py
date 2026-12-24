import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Return transfer half-period for circular coplanar Hohmann transfer.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
