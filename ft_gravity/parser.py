from argparse import ArgumentParser

def build_parser() -> ArgumentParser:
    parser = ArgumentParser()

    parser.add_argument("initial_height", type=float, default=100.0, nargs="?")

    parser.add_argument("gravity", type=float, default=9.8, nargs="?")

    parser.add_argument("restitution", type=float, default=0.7, nargs="?")

    parser.add_argument("dt", type=float, default=0.1, nargs="?")
    
    parser.add_argument("stop_threshold", type=float, default=0.1, nargs="?")

    args = parser.parse_args()
    if(any([
        args.initial_height <= 0.0,
        args.gravity <= 0.0,
        args.restitution <= 0.0,
        args.dt <= 0.0,
        args.stop_threshold <= 0.0
    ])):
        raise Exception("Parse Value Error!")

    return parser